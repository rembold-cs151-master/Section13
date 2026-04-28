class LabelGenerator:
    """Class to generate desired labels on demand"""


if __name__ == "__main__":
    lg = LabelGenerator("Figure ")
    for _ in range(5):
        print(lg.next_label())

    lg = LabelGenerator("P", 0)
    for _ in range(5):
        print(lg.next_label())
