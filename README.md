# Flight Tracker App

A flight tracking and monitoring application for the Beagle Badge, displaying real-time flight information including altitude, speed, distance, and navigation details.

## Features

- **Real-time Flight Monitoring**: Track flight parameters in real-time
- **Comprehensive Data Display**:
  - Current altitude (feet)
  - Ground speed (knots)
  - Distance traveled and remaining
  - Estimated time of arrival
  - Flight phase (Taxiing, Climbing, Cruising, Descending, Landing)

- **Interactive Gauges**: Visual representation of flight metrics
- **Auto-updating Values**: Configurable update intervals
- **Realistic Simulation**: Follows typical flight profiles

## Usage

- **ESC**: Exit application
- **Arrow Keys**: Navigate interface (if applicable)

## Technical Details

- Built with LVGL v9
- Optimized for E-Ink displays (1-bit monochrome)
- Uses arc widgets and labels for data display
- No external API dependencies (simulated data)

## Requirements

- Beagle Badge with LVGL support
- Python with LVGL bindings

## License

MIT License
