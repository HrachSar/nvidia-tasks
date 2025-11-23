import json

def update(initial_meta, command, namespace, values, type_ = 1):
    if isinstance(values, str):
        values = [values]
    
    ns_prefix = namespace + "::"
    namespace_entries = [entry for entry in initial_meta if entry["Name"].startswith(ns_prefix)]
    remaining_meta = [entry for entry in initial_meta if entry not in namespace_entries]
    
    existing = {}
    for entry in namespace_entries:
        existing[(entry["Value"], entry["Type"])] = entry

    if command == "append":
        for v in values:
            key = (v, type_)
            if key not in existing:
                 existing[key] = {"Value": v, "Type": type_}
    elif command == "delete":
        for v in values:
             to_delete = [key for key in existing if key[0] == v]
        for key in to_delete:
                del existing[key]

    new_namespace_entries = []
    for idx, ((v, t), _) in enumerate(sorted(existing.items()), start=1):
        new_namespace_entries.append({
            "Name": f"{namespace}::{idx}",
            "Type": t,
            "Value": v
        }) 

    return remaining_meta + new_namespace_entries

def main():
    with open("task2.json", "r") as f:
        meta = json.load(f)

    meta_new = update(meta, "append", "Build::Tags", ["DX13", "Uplay", "DLSS"], 1)
    meta_new = update(meta_new, "delete", "Build::Categories", "NODRM")

    with open("task2_output.json", "w") as f:
        json.dump(meta_new, f, indent=4)

if __name__ == "__main__":
    main()
