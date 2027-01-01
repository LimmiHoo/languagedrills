# === Stage 64: Замеры производительности ===
# Project: LanguageDrills
import time
import statistics
from datetime import datetime, timedelta

DEMO_COUNT = 1000


def make_demo_records(n):
    records = []
    langs = ["en", "es", "fr"]
    levels = [1, 2, 3]
    for i in range(n):
        word = "drill" + str(i)
        records.append({
            "id": i,
            "word": word,
            "language": langs[i % len(langs)],
            "level": levels[i % len(levels)],
            "next_review": (datetime.now() + timedelta(days=i)).isoformat(),
            "reps": i % 10,
        })
    return records


def time_operation(func, arg, repeats=20):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        func(arg)
        samples.append(time.perf_counter() - start)
    return samples


def measure_search(records, word):
    return next((r for r in records if r["word"] == word), None)


def measure_lookup_by_id(records, record_id):
    return records[record_id]


def measure_find_next_due(records, cutoff=None):
    if cutoff is None:
        cutoff = datetime.now()
    from datetime import datetime
    return [r for r in records if r["next_review"] <= cutoff.isoformat()]


def measure_update_record(records, record_id, field, value):
    rec = records[record_id]
    rec[field] = value
    return rec


def measure_add_record(records):
    new_record = {
        "id": len(records),
        "word": "newword",
        "language": "en",
        "level": 1,
        "next_review": datetime.now().isoformat(),
        "reps": 0,
    }
    records.append(new_record)
    return new_record


def run_benchmarks(records):
    print("Benchmarking LanguageDrills operations on", len(records), "records")
    print("-" * 60)

    word = records[0]["word"]
    rec_id = 500

    search_samples = time_operation(measure_search, records, rec_id)
    lookup_samples = time_operation(measure_lookup_by_id, records, rec_id)
    find_due_samples = time_operation(measure_find_next_due, records)
    update_samples = time_operation(measure_update_record, records, rec_id, "reps")
    add_samples = time_operation(measure_add_record, records)

    def report(name, samples):
        avg_ms = statistics.mean(samples) * 1000
        print(f"{name:25s} avg={avg_ms:.4f} ms  "
              f"min={min(samples) * 1000:.4f} ms  "
              f"max={max(samples) * 1000:.4f} ms")

    report("search_by_word", search_samples)
    report("lookup_by_id", lookup_samples)
    report("find_next_due", find_due_samples)
    report("update_record", update_samples)
    report("add_record", add_samples)


if __name__ == "__main__":
    records = make_demo_records(DEMO_COUNT)
    run_benchmarks(records)
