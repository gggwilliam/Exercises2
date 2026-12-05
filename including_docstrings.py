from math import isfinite, sqrt


def summarize_measurements(
    readings: list[float],
    background: float = 0.0,
    scale: float = 1.0,
    max_abs_value: float | None = None,
) -> tuple[float, float, int]:
    """The function takes a list of measurements in float, which is the only required argument. 
    Optional arguments is background measurment in float, with a default value 
    0.0 if not given by the user. Optional argument is also scale in float, with default 1.0.
    Optional argument is also max absolute value, default is that there is no max abs val. Note that 
    scale must be positive and finite, background must be finite and maximum value cannot be negative, otherwise the function will raise these requirements.
    The function will first subtract the background from the measurements and then scale accordingly.
    Measurements with an absolute value larger than the potentially given max will not be processed. 
    When the measurements have been filtered, the mean and the standard deviation are calculated.
    The function outputs a tuple with the mean, standard deviation and number of valid/processed measurements."""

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

#Example:

numbers = [1.0, 3.0, 4.0, 6.7, 2.3, 1.0]
new_bckgrnd = 0.2
new_scale = 1.4

print("Summarize measurments function output:", summarize_measurements(numbers, new_bckgrnd, new_scale))



def detect_signal_events(
    signal: list[float],
    threshold: float,
    min_hits: int = 2,
    max_gap: int = 0,
) -> list[tuple[int, int, float]]:
    """The function will determine how many events present in a dataset, their start and finish index, and their peak.
    It has two arguments that it need, and two arguments that are optional. First argument that is needed is the signal data
    in the form of a list of floats. The next one is the threshold, on the basis of which the signal is filtered. That is, datapoints
    below the threshold are discarded or treated as gaps. Optional arguments are minimum hits and maximum gap. Minimum hits determines how few
    datapoints above the threshold is needed before an event is registrered. This must be positive. 
    If min_hits isnt positive, the requirement is raised. The same goes if max_gap is negative. 
    Maximum gap determines how many datapoints below the threshold are allowed inbetween datapoints above the threshold for them to be considered part of the same event.
    The function will output a tuple with the start index, the last index+1 and the peak signal for the given event. Last index+1 is given
    because python will included index 0 and exclude index 10  when doing signal[0:10]. One could imagine a relevant dataset would be
    data from a geiger muller counter."""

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


#Example:

signal = [1., 2., 1., 4., 5., 67., 0.1, 5., 6., 1.]

thresh = 0.5

print("Detect signal events output:", detect_signal_events(signal, thresh))