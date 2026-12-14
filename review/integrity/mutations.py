"""Extract the frozen baseline changes without importing its executable checks."""
import ast
from copy import deepcopy
from fixtures import HERE


def literal(filename, variable):
    tree = ast.parse((HERE / "baseline" / filename).read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == variable for t in node.targets
        ):
            return ast.literal_eval(node.value)
    raise KeyError(variable)


def controls():
    for group, count in (("bad", 16), ("other", 6)):
        items = literal("verify_design.py", group)
        if len(items) != count:
            raise ValueError("unexpected control count")
        for i, (pos, path, value) in enumerate(items, 1):
            yield {
                "id": f"{group}-{i}", "base": ["rev1", "rev3", "ask"][pos],
                "changes": [{"path": path, "value": value, "remove": value == "DELETE"}],
            }
    probes = literal("check_review.py", "probes")
    if len(probes) != 10:
        raise ValueError("unexpected probe count")
    for name, path, value in probes:
        yield {"id": name, "base": "rev3", "changes": [{"path": path, "value": value}]}


def mutate(original, changes):
    case = deepcopy(original)
    for change in changes:
        path = change["path"]
        dest = case
        for key in path[:-1]:
            dest = dest[key]
        if change.get("remove"):
            del dest[path[-1]]
        else:
            dest[path[-1]] = deepcopy(change["value"])
    return case
