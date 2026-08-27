import re

SENTENCE_ENDERS = r"[.!?؟\n\r]"
CLAUSE_SEPARATORS = r"[,،:;؛()\[\]{}«»]"

# Define a range in which each sentance will be measured aginst
DEF_RANGE_MAX = 40
DEF_RANGE_MIN = 5


def in_range(txt: str | list) -> bool:
	if isinstance(txt, str):
		txt = txt.split()

	return DEF_RANGE_MIN <= len(txt) <= DEF_RANGE_MAX


def split_corpus(line: str) -> list[str]:
	if not line:
		return []

	raw_sentences = [s.strip() for s in re.split(SENTENCE_ENDERS, line) if s.strip()]
	result = []

	for sentence in raw_sentences:
		if in_range(sentence):
			result.append(sentence)
		else:
			fragments = [f.strip() for f in re.split(CLAUSE_SEPARATORS, sentence) if f.strip()]
			result.extend(pack_segments(fragments, DEF_RANGE_MAX, DEF_RANGE_MIN))

	return result


def pack_segments(
	fragments: list[str], min_len: int, max_len: int, len_fn=lambda s: len(s.split())
) -> list[str]:
	"""
	Greedily merge adjacent fragments (in order) into chunks within [min_len, max_len].
	fragments must already be in original document order.
	"""
	packed = []
	buffer = ""

	for frag in fragments:
		frag = frag.strip()
		if not frag:
			continue

		candidate = f"{buffer} {frag}".strip() if buffer else frag

		if len_fn(candidate) <= max_len:
			buffer = candidate
		else:
			# buffer is as full as it can get without busting max_len
			if buffer:
				packed.append(buffer)
            # start new buffer with the fragment that didn't fit
			buffer = frag

	if buffer:
		# last buffer might be under min_len — merge it into the previous chunk
		if packed and len_fn(buffer) < min_len:
			merged = f"{packed[-1]} {buffer}"
			if len_fn(merged) <= max_len * 1.2:	# allow slight overflow rather than dropping data
				packed[-1] = merged
			else:
				packed.append(
					buffer
				)	# can't merge cleanly, keep as-is (still better than discarding)
		else:
			packed.append(buffer)

	return packed