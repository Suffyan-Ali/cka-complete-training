package main

import (
	appsv1 "k8s.io/api/apps/v1"
	metav1 "k8s.io/apimachinery/pkg/apis/meta/v1"
	"k8s.io/client-go/util/workqueue"
	"testing"
)

func TestLatestState(t *testing.T) {
	n := int32(3)
	d := &appsv1.Deployment{
		ObjectMeta: metav1.ObjectMeta{Generation: 2},
		Spec:       appsv1.DeploymentSpec{Replicas: &n},
		Status:     appsv1.DeploymentStatus{ObservedGeneration: 1, Replicas: 3, UpdatedReplicas: 3, ReadyReplicas: 3, AvailableReplicas: 3},
	}
	if report(d) {
		t.Fatal("stale observed generation")
	}
	d.Status.ObservedGeneration = 2
	d.Status.ReadyReplicas = 2
	if report(d) {
		t.Fatal("only two ready")
	}
	d.Status.ReadyReplicas = 3
	if !report(d) || !report(d) {
		t.Fatal("repeated evaluation must be stable")
	}
}

func TestWorkQueueCoalesces(t *testing.T) {
	q := workqueue.NewTyped[string]()
	defer q.ShutDown()
	q.Add("lab/counter")
	q.Add("lab/counter")
	if q.Len() != 1 {
		t.Fatal("duplicate pending keys")
	}
	key, _ := q.Get()
	q.Add(key)
	q.Add(key)
	if q.Len() != 0 {
		t.Fatal("concurrent handoff of the same key")
	}
	q.Done(key)
	if q.Len() != 1 {
		t.Fatal("expected one follow-up pass")
	}
}
