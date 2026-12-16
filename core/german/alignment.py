"""Word-level IPA comparisons and alignment utilities."""
import unicodedata


def _symbol(value):
    return unicodedata.normalize("NFC", value or "").replace("g", "ɡ").replace("ˈ", "").replace("ˌ", "")


def matching_word_ipa(expected, detected):
    """The reference includes stress marks that the independent phone decoder omits."""
    phones = _symbol(expected)
    return bool(phones) and phones == _symbol(detected)


def _edit_costs(source, target):
    costs = [list(range(len(target) + 1))]
    for i, phone in enumerate(source, 1):
        row = [i]
        for j, other in enumerate(target, 1):
            row.append(min(row[-1] + 1, costs[-1][j] + 1, costs[-1][j - 1] + (phone != other)))
        costs.append(row)
    return costs


def _substitutions(expected, actual, remaining):
    # Follow the optimal path from the start, breaking ties diagonal, delete, insert.
    n, m = len(expected), len(actual)
    i = j = 0
    while i < n and j < m:
        cost = remaining[n-i][m-j]
        if cost == remaining[n-i-1][m-j-1] + (expected[i] != actual[j]):
            if expected[i] and actual[j] and expected[i] != actual[j]:
                yield i, j
            i += 1
            j += 1
        elif cost == remaining[n-i-1][m-j] + 1:
            i += 1
        else:
            j += 1


def _unique_partner(source, target, i, prefix, suffix):
    """Return the paired target index only if all optimal paths assign the same one."""
    optimum = prefix[-1][-1]
    match = None
    remaining = len(source) - i - 1
    for j in range(len(target) + 1):
        after = len(target) - j
        if prefix[i][j] + 1 + suffix[remaining][after] == optimum:
            return None  # a shortest path deletes this phone
        if j < len(target) and prefix[i][j] + (source[i] != target[j]) + suffix[remaining][after-1] == optimum:
            if match is not None:
                return None
            match = j
    return match


def _phone_spans(ipa, phones):
    """Code-point intervals in the original spelling, excluding prefixed stress marks."""
    spans = []
    pos = 0
    for phone in phones:
        while ipa[pos:pos + 1] in ("ˈ", "ˌ"):
            pos += 1
        sound = phone.lstrip("ˈˌ")
        if not sound or not ipa.startswith(sound, pos):
            return []
        end = pos + len(sound)
        spans.append((pos, end))
        pos = end
    return spans if pos == len(ipa) else []
