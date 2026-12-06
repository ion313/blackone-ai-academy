def metrics(actual, predicted):
    if len(actual) != len(predicted) or not actual:
        raise ValueError("Expected equal, nonempty label lists")
    if any(x not in (0, 1) for x in actual + predicted):
        raise ValueError("Binary labels only")
    tp = sum(a == p == 1 for a, p in zip(actual, predicted))
    fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
    fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))
    return {"accuracy": sum(a == p for a, p in zip(actual, predicted))/len(actual),
            "precision": tp/(tp+fp) if tp+fp else 0,
            "recall": tp/(tp+fn) if tp+fn else 0}

if __name__ == "__main__":
    print(metrics([1, 0, 1, 1, 0], [1, 0, 0, 1, 1]))
