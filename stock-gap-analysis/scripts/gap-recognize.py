#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gap Recognition Script for Hong Kong Stocks
Function: Automatically extract the gap price range, judge the gap direction, and initially identify the gap type.
Dependency: pandas (for data processing), no network access required.
Usage: Run directly, input stock K-line data (date, open, high, low, close), output gap information.
"""

import pandas as pd


def recognize_stock_gap(kline_data: pd.DataFrame) -> list:
    """
    Recognize stock gaps from K-line data.
    :param kline_data: DataFrame with columns: ['date', 'open', 'high', 'low', 'close', 'volume']
    :return: List of gap information, each element is a dict.
    """
    if not isinstance(kline_data, pd.DataFrame):
        raise ValueError("Input must be a pandas DataFrame.")

    required_cols = ["date", "open", "high", "low", "close", "volume"]
    if not all(col in kline_data.columns for col in required_cols):
        raise ValueError(f"DataFrame must contain columns: {required_cols}")

    # Sort K-line data by date (ascending)
    kline_data = kline_data.sort_values("date").reset_index(drop=True)
    gaps = []

    # Iterate through K-lines to find gaps (skip the first row)
    for i in range(1, len(kline_data)):
        prev_day = kline_data.iloc[i - 1]
        curr_day = kline_data.iloc[i]

        prev_high = prev_day["high"]
        prev_low = prev_day["low"]
        curr_open = curr_day["open"]
        curr_close = curr_day["close"]
        curr_volume = curr_day["volume"]
        avg_volume = kline_data.iloc[max(0, i - 5) : i][
            "volume"
        ].mean()  # Average volume of past 5 days

        # Calculate gap range and direction
        gap_info = {
            "date": curr_day["date"],
            "prev_date": prev_day["date"],
            "gap_direction": None,
            "gap_range": None,
            "gap_amplitude": 0.0,
            "volume_status": None,
            "initial_type": None,
        }

        # Up Gap (curr_open > prev_high)
        if curr_open > prev_high:
            gap_info["gap_direction"] = "up"
            gap_info["gap_range"] = (prev_high, curr_open)
            gap_amplitude = (curr_open - prev_high) / prev_high * 100
            gap_info["gap_amplitude"] = round(gap_amplitude, 2)

        # Down Gap (curr_open < prev_low)
        elif curr_open < prev_low:
            gap_info["gap_direction"] = "down"
            gap_info["gap_range"] = (curr_open, prev_low)
            gap_amplitude = (prev_low - curr_open) / prev_low * 100
            gap_info["gap_amplitude"] = round(gap_amplitude, 2)

        # No Gap
        else:
            continue

        # Judge volume status
        if curr_volume >= 1.5 * avg_volume:
            gap_info["volume_status"] = "heavy"
        elif 0.8 * avg_volume <= curr_volume < 1.5 * avg_volume:
            gap_info["volume_status"] = "mild"
        else:
            gap_info["volume_status"] = "low"

        # Initial gap type judgment (preliminary, need manual confirmation)
        amplitude = gap_info["gap_amplitude"]
        volume_status = gap_info["volume_status"]

        if amplitude <= 3 and volume_status == "mild":
            gap_info["initial_type"] = "ordinary_gap (preliminary)"
        elif amplitude > 3 and volume_status == "heavy":
            gap_info["initial_type"] = "breakaway_gap (preliminary)"
        elif amplitude > 2 and amplitude <= 5 and volume_status == "mild":
            gap_info["initial_type"] = "continuation_gap (preliminary)"
        elif (
            amplitude <= 4 and volume_status == "high then low"
        ):  # Need manual observation of volume change
            gap_info["initial_type"] = "exhaustion_gap (preliminary)"
        else:
            gap_info["initial_type"] = "to_be_confirmed"

        gaps.append(gap_info)

    return gaps


def print_gap_report(gaps: list):
    """Print gap recognition report in a readable format."""
    if not gaps:
        print("No gaps found in the K-line data.")
        return

    print("=" * 80)
    print("Stock Gap Recognition Report")
    print("=" * 80)
    for idx, gap in enumerate(gaps, 1):
        print(f"\nGap {idx}:")
        print(f"  Date: {gap['date']} (Previous Date: {gap['prev_date']})")
        print(f"  Direction: {gap['gap_direction'].upper()} Gap")
        print(f"  Range: {gap['gap_range'][0]:.2f} - {gap['gap_range'][1]:.2f}")
        print(f"  Amplitude: {gap['gap_amplitude']}%")
        print(f"  Volume Status: {gap['volume_status'].upper()}")
        print(f"  Initial Type: {gap['initial_type']}")
    print("=" * 80)
    print(
        "Note: Initial type is preliminary. Please confirm according to SKILL.md rules."
    )


if __name__ == "__main__":
    # Example: Test with Alibaba-W (9988) K-line data (2026-05-05 to 2026-05-06)
    test_data = pd.DataFrame(
        {
            "date": ["2026-05-05", "2026-05-06"],
            "open": [129.8, 132.4],
            "high": [131.2, 137.3],
            "low": [128.5, 133.1],
            "close": [131.2, 134.2],
            "volume": [15000000, 18000000],  # Mild volume (1.2x average of past 5 days)
        }
    )

    # Recognize gaps
    gaps = recognize_stock_gap(test_data)
    # Print report
    print_gap_report(gaps)
