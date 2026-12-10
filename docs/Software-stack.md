# KissaPissa Software stack

## Minimum requirements

- [ ] A website / web server for controlling & monitoring the devices
    - [ ] Must be accessible from a web browser and a mobile phone.
    - [ ] Must show: 
        1. [ ] Box state (Cleaned or uncleaned since last clean)
        2. [ ] Today's visit count
        3. [ ] Time of last cleaning
        4. [ ] Cleaning history
        5. [ ] Live Camera feed
    - [ ] Must be able to configure the device remotely through said web:
        - [ ] Configure wifi (preferably)
        - [ ] Configure HA (if user has)
        - [ ] Configure NH3 threshold
        - [ ] Mark litterbox as cleaned
    - [ ] A dashboard reporting all sensors values, including camera feed.
        - [ ] This requires Backend APIs reporting sensors value and camera output.

`Note:` Machine Learning is currently a goal under aim, not a required feature.

- [ ] The backend server -- In this sense / context, is the `app` (TM). It orchestrates everything, including serving the frontend, hosting API, managing Machine Learning, and the physical user-interface -- namely, the KissaPissa.
    - got him coffe[ ] A `daemon` (for now) managing the sensors: 
        1. [ ] Camera               Enabled when receive signals from sensors.
        2. [ ] Gas sensor           100% uptime
        3. [ ] PIR sensor           100% uptime
        4. [ ] Load cell sensors    100% uptime
        5. [ ] Machine Learning     Debating... 
    - [ ] APIs to fetch sensors' values and outputs:
        1. [ ] Camera   
        2. [ ] Gas sensor
        3. [ ] PIR sensor
        4. [ ] Load cell sensors
    - [ ] A simple app library to manage MQTT-related task:
        - [ ] Sending MQTT to an optional HomeAss
    - [ ] Control device feedback via the RGB LED states.

## Technical requirements
- Frontend is implemented using ReactJS + Typescript + Vite
- Backend is implemented using Python + FastAPI
    - [ ] We need a Python / Pip venv for the Python backend
- Storage and database is managed by SQLite.

## Machine Learning Pipeline (MLP, Draft)
- The ideal Machine Learning initial flow should be as is. The ideal flow assumes any previous steps has been achieved:
    1. The PIR sensor should first detect if something is present
    2. The Camera is then enabled to snap a picture of said 'thing'.
    3. If a Cat is present, the image / media is sent to the MLP

- The MLP upon brainstorm should work like this:
    - The MLP is trained specifically to differentiate between cats. It should have the ability to tell between two cats.
    - Fine tuning it while keeping the KissaPissa active, using images snapped by the machine's Camera module.
        - At this stage, the user needs to manually tag the image with what cat it is.

## Design choices (Draft)
- PIR is only used for enabling the Camera (perhaps along side the loadcell sensors?). The Camera should have a default 1-minute timeout of automatically shutdown if the PIR doesn't detect anything.
- Gas sensor and Load cells is 100% uptime.


## Appendix
HA  :   Home Assistent
