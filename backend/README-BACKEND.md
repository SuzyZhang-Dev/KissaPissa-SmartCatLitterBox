# Documentation for KissaPissa Backend architecture

## Introduction
- It has been decided that the project will use FastAPI as Backend -- the App. The App will serve sensor data to the Frontend via HTTPS.

## API Requirements
- All API should be routed over `/api`
    - `/api/gass`   : Gas sensor data
    - `/api/pirs`   : PIR sensor data
    - `/api/cmra`   : Camera data
    - `/api/load`   : Load cells data
- All users request should be routed over `/usr`
    - `/usr/nh3`    : User changes Ammonia threshold
    - `/usr/clean`  : User checks that they have cleaned the box
    - `/usr/cat`    : User configure cats within the family. Within this route should be settings anything cat-related
