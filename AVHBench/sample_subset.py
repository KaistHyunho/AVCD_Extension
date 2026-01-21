import json, random
from collections import defaultdict

SRC = "/workspace/AVHBench/QA.json"
OUT = "/workspace/AVHBench/QA_subset_200.json"
N = 200
SEED = 42

qa = json.load(open(SRC))
by_task = defaultdict(list)
for x in qa:
    by_task[x["task"]].append(x)

random.seed(SEED)

# task 비율대로 샘플링
total = len(qa)
subset = []
for task, items in by_task.items():
    k = max(1, round(N * len(items) / total))
    subset.extend(random.sample(items, min(k, len(items))))

# 반올림 때문에 N 넘을 수 있어서 정리
random.shuffle(subset)
subset = subset[:N]

json.dump(subset, open(OUT, "w"), ensure_ascii=False, indent=2)
print("wrote", OUT, "len=", len(subset), "num_tasks=", len(by_task))
PY
