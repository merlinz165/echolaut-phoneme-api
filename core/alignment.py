"""Match model events across every minimum-cost alignment of the accepted readings."""
from collections import defaultdict
arp = set("AA AE AH AO AW AY B CH D DH EH ER EY F G HH IH IY JH K L M N NG OW OY P R S SH T TH UH UW V W Y Z ZH".split())
ipa = dict(zip("ɑ æ ə aʊ aɪ b ʧ d ð ɾ ɛ ɝ eɪ f g h ɪ i ʤ k l m n ŋ oʊ ɔɪ p ɹ s ʃ t θ ʊ u v w j z".split(),
               "AA AE AH AW AY B CH D DH FLAP EH ER EY F G HH IH IY JH K L M N NG OW OY P R S SH T TH UH UW V W Y Z".split(), strict=True))
ignored = {"", " ", "|", "<pad>", "[PAD]", "sil", "<blank>", "<bos>", "<eos>"}
# Keep Koel's original IPA tokens in the inference results. Map only interpretable
# broad categories to the SpeechOcean inventory when comparing with its labels.
# Koel's Buckeye converter explicitly distinguishes composed ĩ (IHN) from i + tilde (IYN).
koel_ipa = {
    **ipa,
    "ʌ":"AH", "ɒ":"AA", "ɔ":"AO", "əʊ":"OW", "ɚ":"ER", "ɜ":"ER",
    "r":"R", "ɡ":"G", "ʒ":"ZH", "tʃ":"CH", "dʒ":"JH",
    "kʰ":"K", "pʰ":"P", "sʰ":"S", "θʰ":"TH", "n̩":"N", "l̩":"L", "m̩":"M", "ŋ̍":"NG",
    "ĩ":"IH", "ĩ":"IY", "ʊ̃":"UH", "æ̃":"AE", "ɛ̃":"EH", "ɑ̃":"AA", "ə̃":"AH", "ə̥":"AH",
    "aɪ̃":"AY", "oʊ̃":"OW",
}

def same(reference, heard):
    return reference == heard or (reference in ("D", "T") and heard == "FLAP")


def align(forms, hypothesis):
    # Each word's allowed phone strings are parallel paths with a common end node.
    edges = defaultdict(list)
    gaps = {}
    last = 0
    for wi, variants in enumerate(forms):
        begin = last
        # A word without reference phones can consume any number of tokens.
        # Keep all equally good boundaries when checking the adjacent words.
        if not variants:
            last += 1
            gaps[begin] = last
            continue
        end = begin + 1 + sum(len(v) - 1 for v in variants)
        next_node = begin + 1
        for variant in variants:
            curr = begin
            for pi, p in enumerate(variant):
                dst = end if pi + 1 == len(variant) else next_node
                edges[curr].append((dst, wi, pi, p))
                if dst != end:
                    next_node += 1
                curr = dst
        last = end
    # Minimum edit costs from each end of the pronunciation graph. An edge
    # can explain an observation iff prefix + edge + suffix is the optimum.
    size = len(hypothesis)
    infinity = last + size + 1
    prefix = [[infinity] * (size + 1) for _ in range(last + 1)]
    prefix[0][0] = 0
    for node in range(last + 1):
        for j in range(size + 1):
            cost = prefix[node][j]
            if node in gaps:
                dest = gaps[node]
                prefix[dest][j] = min(prefix[dest][j], cost)
                if j < size:
                    prefix[node][j + 1] = min(prefix[node][j + 1], cost)
            if j < size:
                prefix[node][j + 1] = min(prefix[node][j + 1], cost + 1)
            for dest, _, _, phone in edges[node]:
                prefix[dest][j] = min(prefix[dest][j], cost + 1)
                if j < size:
                    matched = cost + int(not same(phone, hypothesis[j]))
                    prefix[dest][j + 1] = min(prefix[dest][j + 1], matched)
    suffix = [[infinity] * (size + 1) for _ in range(last + 1)]
    suffix[last][size] = 0
    for node in reversed(range(last + 1)):
        for j in reversed(range(size + 1)):
            if node in gaps:
                suffix[node][j] = suffix[gaps[node]][j]
                if j < size:
                    suffix[node][j] = min(suffix[node][j], suffix[node][j + 1])
            if j < size:
                suffix[node][j] = min(suffix[node][j], 1 + suffix[node][j + 1])
            for dest, _, _, phone in edges[node]:
                suffix[node][j] = min(suffix[node][j], 1 + suffix[dest][j])
                if j < size:
                    matched = int(not same(phone, hypothesis[j])) + suffix[dest][j + 1]
                    suffix[node][j] = min(suffix[node][j], matched)

    best = prefix[last][size]
    by_slot, by_output = defaultdict(set), defaultdict(set)
    for node in range(last + 1):
        for j in range(size + 1):
            cost = prefix[node][j]
            if node in gaps and j < size and cost + suffix[node][j + 1] == best:
                by_output[j].add(None)
            if j < size and cost + 1 + suffix[node][j + 1] == best:
                by_output[j].add(None)
            for dest, wi, pi, phone in edges[node]:
                if cost + 1 + suffix[dest][j] == best:
                    by_slot[wi, pi].add(None)
                if j < size and cost + int(not same(phone, hypothesis[j])) + suffix[dest][j + 1] == best:
                    by_slot[wi, pi].add(j)
                    by_output[j].add((wi, pi, phone))
    return by_slot, by_output

