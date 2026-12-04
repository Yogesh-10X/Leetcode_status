class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        words = sentence.split(" ")
        mult = (100 - discount) / 100
        for i, w in enumerate(words):
            if w.startswith("$") and len(w) > 1 and w[1:].isdigit():
                words[i] = f"${int(w[1:]) * mult:.2f}"
        return " ".join(words)