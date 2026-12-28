# Reading the Signals

This note explains, in plain documentation language, how to read the two outputs discussed in the published paper behind this repository: remaining-useful-life (RUL) prediction and anomaly detection on the NASA IMS Bearing Dataset.

## Remaining-useful-life (RUL) prediction

RUL prediction asks a forward-looking question: given the bearing signal observed so far, how much useful life is estimated to remain before failure? Read this output as a planning signal. It is meant to help a maintenance team think about timing — when to inspect, schedule work, or prepare a replacement — rather than as a statement that a bearing has already failed.

## Anomaly detection

Anomaly detection asks a present-focused question: does the current bearing signal look different from the pattern expected during normal operation? Read this output as an attention signal. It flags behaviour that deserves a closer look, even before any estimate of remaining life is made.

## Why both outputs are reported together

The two outputs answer different questions, so neither replaces the other. Anomaly detection helps notice that something has changed; RUL prediction helps reason about how much time may remain. Reporting them together in the paper gives a fuller picture of predictive maintenance: first detecting unusual behaviour, then estimating the remaining useful life so maintenance can be planned rather than only reacted to.

## About this repository

This repository is a documentation companion to the published paper "Remaining Useful Life Prediction and Anomaly Detection for Predictive Maintenance Using Machine Learning on the NASA IMS Bearing Dataset" (International Journal of Advanced Research, July 31, 2026). This note adds no new experiments, code, datasets, or results beyond that paper; it only explains how to read the paper's two outputs.
