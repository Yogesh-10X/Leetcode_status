class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)
        missing = 3 - (
            any(c.islower() for c in password) +
            any(c.isupper() for c in password) +
            any(c.isdigit() for c in password)
        )

        replace = 0
        one_seq = two_seq = 0
        i = 2
        while i < n:
            if password[i] == password[i - 1] == password[i - 2]:
                length = 2
                while i < n and password[i] == password[i - 1]:
                    length += 1
                    i += 1
                replace += length // 3
                if length % 3 == 0:
                    one_seq += 1
                elif length % 3 == 1:
                    two_seq += 1
            else:
                i += 1

        if n < 6:
            return max(missing, 6 - n)
        if n <= 20:
            return max(missing, replace)

        delete = n - 20
        replace -= min(delete, one_seq)
        replace -= min(max(delete - one_seq, 0), two_seq * 2) // 2
        replace -= max(delete - one_seq - 2 * two_seq, 0) // 3
        return delete + max(missing, replace)