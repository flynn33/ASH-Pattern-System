# Structural topology expansion in APS 2.0

The normative topology contract is [branching semantics](branching-semantics.pseudo.md). It defines the ordered ternary tree, every node identifier, the generation and global ordinals, lineage, limits and diagnostics. The root path is `R`. Children append `/C`, `/P` and `/N`, respectively. Include the root, every intermediate level and the requested frontier. The complete result also carries a separate leaf list.

## Generation plan projection

The generation planner consumes the full node list in the order returned by the canonical operation. Apply any configured resource limit before materializing a list. Propagate validation diagnostics without returning a partial plan.

```text
FUNCTION generate_topology(depth: Integer) -> List<TopologyNode> OR diagnostic_failure
    request = TopologyRequest(requested_depth = depth, resource_limit = configured_limit_or_none)
    result = expand_topology(request)
    IF result is diagnostic_failure THEN RETURN result END IF
    RETURN result.nodes
END FUNCTION
```

At depth zero there is one root and the leaf list contains that root. At depth two the list contains 13 nodes and the frontier has 9 leaves. Topology alone never assigns states. Explicit codeword transitions belong to an optional branch profile. See the [ASH-Model mapping](../../MIGRATION-GUIDE.md#optional-ash-model-branch-profile).
