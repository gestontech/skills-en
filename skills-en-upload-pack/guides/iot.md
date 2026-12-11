# 📡 Hardware and IoT

*Secure, low-power connected devices*

Connected devices live for years in places you cannot easily reach. Security, updates and power budgets decide success.

## Why this matters

A device you cannot update or secure becomes a liability.

## The mental model

- **Per-device identity.**
- **Signed updates with rollback.**
- **Sleep as much as possible.**

## The playbook

1. Give each device unique credentials; no shared defaults.
2. Encrypt all communication; sign firmware.
3. Support over-the-air updates with dual partitions and staged rollout.
4. Design topics and messages deliberately for MQTT or BLE.
5. Measure current in each state and batch radio use.
6. Buffer data at the edge during outages.

## Common mistakes

- The same password on every unit.
- Updating all devices at once.
- Polling sensors every second.
- Assuming the connection never drops.
- Sending every raw reading.
- Testing only by hand.

## Worked example

| Concern | Practice |
|---|---|
| Security | Unique keys, TLS, signed firmware |
| Updates | Staged rollout with rollback |
| Power | Sleep, wake on events, batch transmissions |
| Connectivity | Reconnect logic and buffering |
| Testing | Logic on a computer, drivers on hardware in the loop |

## When to do what

| Situation | Do this |
|---|---|
| Many devices | Central identity and remote management |
| Battery life short | Measure each state’s current |
| Intermittent network | Edge gateway with buffer |
| Measurements drift | Calibrate against a reference |

## Checklist

- [ ] Unique credentials per device.
- [ ] Firmware signed.
- [ ] Rollback tested.
- [ ] Power budget measured.
- [ ] Reconnect logic tested.
- [ ] Logs and updates manageable remotely.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`bluetooth-basics`](../skills/iot/bluetooth-basics/SKILL.md) | Reliable Bluetooth Low Energy |
| [`edge-gateways`](../skills/iot/edge-gateways/SKILL.md) | Aggregate at the edge |
| [`embedded-testing`](../skills/iot/embedded-testing/SKILL.md) | Test firmware |
| [`firmware-updates`](../skills/iot/firmware-updates/SKILL.md) | Update devices safely |
| [`iot-device-security`](../skills/iot/iot-device-security/SKILL.md) | Secure connected devices |
| [`low-power-design`](../skills/iot/low-power-design/SKILL.md) | Make batteries last |
| [`mqtt-basics`](../skills/iot/mqtt-basics/SKILL.md) | Messaging for devices |
| [`sensor-calibration`](../skills/iot/sensor-calibration/SKILL.md) | Trust your measurements |
