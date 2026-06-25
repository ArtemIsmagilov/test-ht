import json


def find_values(list_tests):
    for v in list_tests:
        id = v["id"]
        title = v["title"]
        if id not in values:
            reports["tests"].append({"id": id, "title": title, "value": "empty"})
        else:
            reports["tests"].append({"id": id, "title": title, "value": values[id]})
        if v.get("values"):
            find_values(v["values"])


def main():
    with open(input()) as file:
        data_tests = json.loads(file.read())
    find_values(data_tests["tests"])
    with open(input(), "w") as file:
        file.write(json.dumps(reports, indent=2))


if __name__ == "__main__":
    with open(input()) as file:
        data_values = json.loads(file.read())
    values = {d["id"]: d["value"] for d in data_values["values"]}
    reports = {"tests": []}
    main()
