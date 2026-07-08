def create_batches(items, batch_size=3):
    batches = []

    for i in range(0, len(items), batch_size):
        batches.append(items[i:i + batch_size])

    return batches
