class PipelineMetrics:

    def __init__(self):
        self.discovered = 0
        self.filtered = 0
        self.recovered = 0
        self.fetched = 0
        self.extracted = 0
        self.valid = 0
        self.saved = 0
        self.failed = 0
        self.duplicates = 0

    def summary(self):
        print()
        print("=" * 70)
        print("PIPELINE SUMMARY")
        print("=" * 70)
        print(f"Discovered : {self.discovered}")
        print(f"Filtered   : {self.filtered}")
        print(f"Recovered  : {self.recovered}")
        print(f"Fetched    : {self.fetched}")
        print(f"Extracted  : {self.extracted}")
        print(f"Valid      : {self.valid}")
        print(f"Duplicates : {self.duplicates}")
        print(f"Saved      : {self.saved}")
        print(f"Failed     : {self.failed}")
        print("=" * 70)
