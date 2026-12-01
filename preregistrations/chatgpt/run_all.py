import argparse, hashlib, json, re
from pathlib import Path
p=argparse.ArgumentParser(description="Read-only stage0 verifier; no analytical implementation claimed")
p.add_argument("--verify-stage0",action="store_true")
a=p.parse_args()
if not a.verify_stage0: p.error("Only --verify-stage0 is available; analysis is not authorized or implemented")
b=Path(__file__).resolve().parent
r=(b/"preregistration_v1.json").read_bytes()
assert not r.startswith(bytes.fromhex("efbbbf")) and b"\r" not in r
obj=json.loads(r)
assert r==(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()
actual=hashlib.sha256(r).hexdigest()
expected=(b/"preregistration.sha256").read_text().split()[0]
assert actual==expected,"Registration checksum mismatch"
q=(b/"sources/quranic-corpus-morphology-0.4.txt").read_bytes()
inventory=json.loads((b/"qac_technical_inventory.json").read_text())
assert hashlib.sha256(q).hexdigest()==inventory["sha256"]
assert hashlib.sha1(b"blob "+str(len(q)).encode()+b"\0"+q).hexdigest()=="b91cec6e95d5e0306550b4aedacc7380dc71152a"
roots=set(re.findall(r"(?:^|[|\t])ROOT:([^|\s]+)",q.decode(),re.M))
assert len(roots)==inventory["distinct_roots"]==obj["quran_root_count"]["value"]
required={"id","research_question","null_hypothesis","alternative_hypothesis","analysis_unit","variables","inclusion","exclusion","extraction_algorithm","primary_metric","secondary_metrics","expected_direction","minimum_meaningful_effect","statistical_test","success_criterion","failure_criterion","inconclusive_criterion","planned_weight","missing_and_ambiguous","resampling_unit","root_extraction_tool","development_calibration_holdout","imitation_attempts"}
assert all(required <= set(t) for t in obj["tests"])
assert len({t["id"] for t in obj["tests"]})==len(obj["tests"])
split=obj["imitation_split"]
ids=split["development"]+split["calibration"]+split["holdout"]
assert sorted(ids)==list(range(1,115))
assert not (b/"preregistration_shared.json").exists(),"Shared file now exists: verify its supplied hash separately"
state=json.loads((b/"execution_state.json").read_text())
assert state["analytical_execution_started"] is False and state["tests_executed"]==[]
print(json.dumps({"registration_sha256":actual,"qac_root_count":len(roots),"registered_tests":len(obj["tests"]),"status":"PASS: stage0 integrity only; no analysis run"},ensure_ascii=False,indent=2))
