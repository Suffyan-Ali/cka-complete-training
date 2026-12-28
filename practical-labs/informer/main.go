// A read-only observer for Lesson 1.3. Real Deployment controllers own all writes.
package main

import (
	"context"
	"flag"
	"fmt"
	"os"
	"strings"
	"time"

	appsv1 "k8s.io/api/apps/v1"
	metav1 "k8s.io/apimachinery/pkg/apis/meta/v1"
	appsclient "k8s.io/client-go/kubernetes/typed/apps/v1"
	"k8s.io/client-go/tools/cache"
	"k8s.io/client-go/tools/clientcmd"
	"k8s.io/client-go/util/workqueue"
)

const deploymentName = "counter"

// Re-evaluate the latest cached state on each pass. Never mutate cached objects.
func report(d *appsv1.Deployment) bool {
	if d.Spec.Replicas == nil || d.DeletionTimestamp != nil {
		return false
	}
	want := *d.Spec.Replicas
	s := d.Status
	fmt.Printf("CACHE desired=%d ready=%d available=%d generation=%d observed=%d rv=%s\n",
		want, s.ReadyReplicas, s.AvailableReplicas, d.Generation, s.ObservedGeneration, d.ResourceVersion)
	return want == 3 && s.ObservedGeneration == d.Generation &&
		s.ReadyReplicas == want && s.AvailableReplicas == want &&
		s.UpdatedReplicas == want && s.Replicas == want
}

func observe(ctx context.Context, clusterContext, ns string) error {
	if clusterContext == "" || !strings.HasPrefix(ns, "cka-m01-l03-") {
		return fmt.Errorf("pass --context and the generated --namespace from Lab 01.03")
	}
	loader := clientcmd.NewNonInteractiveDeferredLoadingClientConfig(
		clientcmd.NewDefaultClientConfigLoadingRules(),
		&clientcmd.ConfigOverrides{CurrentContext: clusterContext})
	config, err := loader.ClientConfig()
	if err != nil {
		return err
	}
	client, err := appsclient.NewForConfig(config)
	if err != nil {
		return err
	}

	// Limit this informer to one named Deployment in one namespace.
	lw := cache.NewFilteredListWatchFromClient(client.RESTClient(), "deployments", ns,
		func(options *metav1.ListOptions) { options.FieldSelector = "metadata.name=" + deploymentName })
	informer := cache.NewSharedIndexInformer(lw, &appsv1.Deployment{}, 0, cache.Indexers{})
	q := workqueue.NewTyped[string]()
	defer q.ShutDown()

	// Both network initialization and later updates can produce notifications.
	enqueue := func(obj any) {
		key, err := cache.DeletionHandlingMetaNamespaceKeyFunc(obj)
		if err == nil {
			q.Add(key)
		}
	}
	_, err = informer.AddEventHandler(cache.ResourceEventHandlerFuncs{
		AddFunc:    enqueue,
		UpdateFunc: func(_, newer any) { enqueue(newer) },
		DeleteFunc: enqueue,
	})
	if err != nil {
		return err
	}

	go informer.RunWithContext(ctx)
	if !cache.WaitForCacheSync(ctx.Done(), informer.HasSynced) {
		return fmt.Errorf("initial cache sync failed; check list/watch permissions and context")
	}
	fmt.Println("SYNCED: initial store populated")
	go func() { <-ctx.Done(); q.ShutDown() }()
	for {
		key, shutdown := q.Get()
		if shutdown {
			return ctx.Err()
		}
		// The queue carries a key. The cache may already be ahead of the callback.
		obj, exists, err := informer.GetStore().GetByKey(key)
		if err != nil {
			q.Done(key)
			return err
		}
		reached := false
		if exists {
			reached = report(obj.(*appsv1.Deployment))
		} else {
			fmt.Println("ABSENT: the Deployment is no longer in the cache")
		}
		q.Done(key)
		if reached {
			fmt.Println("CONVERGED: three updated, ready and available replicas")
			return nil
		}
	}
}

func main() {
	clusterContext := flag.String("context", "", "explicit learning-cluster context")
	ns := flag.String("namespace", "", "generated namespace from the lab")
	limit := flag.Duration("timeout", 8*time.Minute, "maximum observation time")
	flag.Parse()
	ctx, cancel := context.WithTimeout(context.Background(), *limit)
	err := observe(ctx, *clusterContext, *ns)
	cancel()
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
