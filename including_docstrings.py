from math import isfinite, sqrt


def summarize_measurements(
    readings: list[float],
    background: float = 0.0,
    scale: float = 1.0,
    max_abs_value: float | None = None,
) -> tuple[float, float, int]:
    """ Description:
            Computes the mean, standard deviation and number of valid/processed
            measurements in a list of measurements.

        Args:
            readings (list[float]): A list of measurements.
            background (float): Background measurement to subtract from each
                measurement. Defaults to 0.0.
            scale (float): Scaling factor applied to the measurements.
                Defaults to 1.0.
            max_abs_value (float | None): Maximum allowed absolute value for
                a measurement. Measurements exceeding this value are excluded.
                Defaults to None (no maximum).

        Returns:
            tuple: A tuple containing the mean, standard deviation and number
                of valid/processed measurements.

        Raises:
            ValueError: If readings is empty, scale is not positive and finite, background is not
                finite, if max_abs_value is negative or if no measurements are valid.

        Example: 
            numbers = [1.0, 3.0, 4.0, 6.7, 2.3, 1.0]
            new_bckgrnd = 0.2
            new_scale = 1.4
            summarize_measurements(numbers, new_bckgrnd, new_scale)
            returns (3.9199999999999995, 2.751750957723706, 6)
    """

    if not readings:
        raise ValueError("No measurements provided")

    if not isfinite(scale) or scale <= 0:
        raise ValueError("Scale must be positive and finite")

    if not isfinite(background):
        raise ValueError("Background must be finite")

    if max_abs_value is not None and max_abs_value < 0:
        raise ValueError("Maximum value cannot be negative")

    processed = []

    for reading in readings:
        if not isfinite(reading):
            continue

        value = (reading - background) * scale

        if max_abs_value is not None and abs(value) > max_abs_value:
            continue

        processed.append(value)

    if not processed:
        raise ValueError("No valid measurements remaining")

    mean = sum(processed) / len(processed)

    variance = sum((value - mean) ** 2 for value in processed) / len(processed)

    return mean, sqrt(variance), len(processed)


def detect_signal_events(
    signal: list[float],
    threshold: float,
    min_hits: int = 2,
    max_gap: int = 0,
) -> list[tuple[int, int, float]]:
    """ Description:
            The function will determine how many events present in a dataset,
                their start and finish index, and their peak.

        Args:
            signal (list[float]): Signal data in the form of a list of floats.
            threshold (float): The threshold on the basis of which the signal
                is filtered. That is, datapoints below the threshold are
                discarded or treated as gaps.
            min_hits (int): Determines how few datapoints above the threshold
                is needed before an event is registered. This must be positive.
            max_gap (int): Determines how many datapoints below the threshold
                are allowed in between datapoints above the threshold for them
                to be considered part of the same event.

        Returns:
            List: A list with tuples with the start index, the last index+1 and the peak
                signal for the given event. Last index+1 is given because
                Python will include index 0 and exclude index 10 when doing
                signal[0:10].

        Raises:
            ValueError: If min_hits isn't positive or if max_gap is negative.
    

        Example:
            signal = [1., 2., 1., 4., 5., 67., 0.1, 5., 6., 1.]
            thresh = 0.5
            detect_signal_events(signal, thresh) returns [(0, 6, 67.0), (7, 10, 6.0)]        

            One could imagine a relevant dataset would be data from a
            Geiger-Müller counter.
"""

    if min_hits < 1:
        raise ValueError("min_hits must be positive")

    if max_gap < 0:
        raise ValueError("max_gap cannot be negative")

    events = []
    start = None
    last_hit = -1
    hits = 0
    peak = float("-inf")

    for i in range(len(signal)):

        if signal[i] > threshold:

            if start is None:
                start = i
                hits = 0
                peak = signal[i]

            hits += 1
            peak = max(peak, signal[i])
            last_hit = i

        elif start is not None and i - last_hit > max_gap:

                if hits >= min_hits:
                    events.append((start, last_hit + 1, peak))

                start = None
                hits = 0
                peak = float("-inf")

    if start is not None and hits >= min_hits:
        events.append((start, last_hit + 1, peak))

    return events


