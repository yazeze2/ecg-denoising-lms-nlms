"""Regenerate the README comparison chart from the synthetic example."""

from pathlib import Path

import demo


def chart():
    clean, mixture, lms, nlms = demo.run()
    start, stop = 6, 9  # Seconds shown in the plot. Scores use the full evaluation window.
    left, width = 188, 936
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1184 570" width="1184" height="570" role="img">',
        '<title>Synthetic ECG before and after adaptive noise cancellation</title>',
        '<desc>Three aligned traces compare the input and two outputs to the clean waveform. '
        'Both filters reduce noise in this simulation. The vertical scale is shared.</desc>',
        '<rect width="1184" height="570" rx="18" fill="#101f31"/>',
        '<g font-family="Segoe UI,Arial,sans-serif" fill="#f4f8fa">',
        '<text x="42" y="50" font-size="26" font-weight="600">Synthetic ECG</text>',
        '<text x="246" y="49" font-size="19" fill="#adc2d5">360 Hz  /  shared amplitude scale</text>',
        '<path d="M886 42h50" stroke="#d4dbe6" stroke-width="2" stroke-dasharray="6 5"/>',
        '<text x="949" y="49" font-size="19">Clean template</text>',
        '<path d="M42 76h1100" stroke="#37495e"/>',
    ]

    def trace(series, y, stroke, style):
        points = []
        for i in range((stop - start) * demo.FS + 1):
            x = left + width * i / ((stop - start) * demo.FS)
            value = series[start * demo.FS + i]
            points.append(f"{x:.1f},{y - 54 * value:.1f}")
        return f'<polyline fill="none" stroke="{stroke}" {style} points="{" ".join(points)}"/>'

    for i in range(7):
        x = left + width * i / 6
        parts.extend([
            f'<path d="M{x} 94v382" stroke="#24394d"/>',
            f'<text x="{x}" y="506" font-size="17" text-anchor="middle" '
            f'fill="#adc2d5">{start + i / 2:.1f} s</text>',
        ])

    rows = [
        ("Input", mixture, "#ffa477"),
        ("LMS", lms, "#58debf"),
        ("NLMS", nlms, "#85baff"),
    ]
    for index, (name, signal, color) in enumerate(rows):
        y = 171 + 133 * index
        score = demo.snr_db(clean, signal)
        parts.extend([
            f'<text x="42" y="{y - 19}" font-size="23" font-weight="600" fill="{color}">{name}</text>',
            f'<text x="42" y="{y + 11}" font-size="18">{score:.2f} dB</text>',
            f'<path d="M{left} {y}h{width}" stroke="#405369"/>',
            trace(clean, y, "#d4dbe6", 'stroke-width="2" stroke-dasharray="6 5"'),
            trace(signal, y, color, 'stroke-width="2" stroke-linejoin="round"'),
        ])

    parts.extend([
        '<text x="42" y="549" fill="#adc2d5" font-size="18">'
        'SNR scored over seconds 2–12. Traces show seconds 6–9. Amplitude in arbitrary units.</text>',
        '</g></svg>',
    ])
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    Path(__file__).with_name("comparison.svg").write_bytes(chart().encode("utf-8"))
