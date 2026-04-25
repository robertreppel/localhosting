COMPANIES = ["Puget", "Bob Moore"]


class CompanyPrefab:
    def __init__(self):
        self.selected: str | None = None

    def prompt(self) -> str:
        print("Select a company:")
        for i, name in enumerate(COMPANIES, start=1):
            print(f"  {i}. {name}")

        while True:
            raw = input("Enter number: ").strip()
            if raw in {str(i) for i in range(1, len(COMPANIES) + 1)}:
                self.selected = COMPANIES[int(raw) - 1]
                return self.selected
            print(f"Please enter 1 or 2.")


if __name__ == "__main__":
    prefab = CompanyPrefab()
    company = prefab.prompt()
    print(f"You selected: {company}")
