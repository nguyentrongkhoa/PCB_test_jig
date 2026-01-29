from WF_SDK import *  # import instruments

import matplotlib.pyplot as plt   # needed for plotting
import pandas as pd # for writing recorded data to a CSV file
import numpy as np
import os
import threading

from time import sleep            # needed for delays
from pathlib import Path 

"""-----------------------------------------------------------------------"""

def generate_mux_control_signal(count, num_of_bits=3):
    """Takes in a decimal number and returns a list of binary control signals for the multiplexer

    Args:
        count (int): a decimal number that is the signal to be selected. This should not be greater than the number of signals minus 1
        num_of_bits (int, optional): Describes the type of mux. 1 means 2:1 mux, 2 means 4:1 and 3 means 8:1 etc. Defaults to 3.
    """
    # error handling
    if count >= 2 ** num_of_bits:
        print('Input is not in the acceptable range')
        return None

    else:
        # extract the bits one by one, starting with the LSB
        # NOTE: the first number of the result is the LSB, the MSB is the last one in the list
        return [(count >> i) & 0b1 for i in range(num_of_bits)]

"""
NOTE: the try block below marks the start of the main test

TESTPOINT DESCRIPTION: (this is copied from the README.md file of this project)

1. TP1 (V_USB): 0-5V
2. TP2 (V_FAN): ideally 12V, but should stay between 10.8-13.1V
3. TP4 (MCU_DVCC/LDO_OUT): ideally 3.3V, but can drop down to 3.0-0.2=2.8V when battery is empty. Acceptable power supply for the MSP430 should range from 1.8-3.6V
4. J5 (V_CHG): battery voltage
5. J7 (V_LOAD): output of the charging module. Should be 4.2V in normal operation, but can drop down to 3.0V when battery is empty
6. J4_1, J4_2 (FAN_PWM_LEFT&RIGHT): 3.3V @ 25kHz

CONNECTING TESTPOINTS TO CD4053B MULTIPLEXER & TO AD3:

- TP1 and TP2 are connected to ax and ay of the mux & the output of the mux is connected to scope channel 1
- TP4 and J5 are connected to bx and by & the output of the mux is connected to scope channel 2
- DIO pins 0 and 1 of the AD3 will be used to output MUX control signals for scope channels 1 and 2 
- J4_1 and J4_2 are connected to DIO pins 14 and 15 of the AD3

TESTING PROCEDURE:

NOTE: to stop the program correctly, press Ctrl-C in the terminal to generate a KeyboardInterruptEvent
"""

# TODO: change this whenever a new test is started
TEST_NUMBER = 14

BASE_DIR = Path(__file__).resolve().parent # robustly points to /custom_code 
TEST_RESULTS_DIR = BASE_DIR/'test_results' # every .csv file will be saved here

stop_event = threading.Event()

# this will be executed in a separate thread
def analog_measure(device_data):

    print('analog_measure started')
    # defining all constants
    CSV_FILENAME = TEST_RESULTS_DIR/f'test_{TEST_NUMBER}.csv'
    DF_BUFFER_SIZE = 5
    TIME_BETWEEN_MEASUREMENTS = 1 # in seconds

    # TODO: make sure this is correct
    CH1_SIGNALS = ['BAT+'] 
    CH2_SIGNALS = ['V_LOAD']
    ALL_SIGNALS = CH1_SIGNALS + CH2_SIGNALS # concatenate all signals into 1 list

    # handle devices without analog I/O channels
    if device_data.name != "Digital Discovery":
        # initialize the scope with default settings
        scope.open(device_data, amplitude_range=20) # measures max +-20V
        scope.trigger(device_data, enable=True, source=scope.trigger_source.analog, channel=1, level=0)
        scope.trigger(device_data, enable=True, source=scope.trigger_source.analog, channel=2, level=0)
        sleep(1) # 1 second

        # DIO pins 0 and 1 as output for MUX control signals
        static.set_mode(device_data, channel=0, output=True)
        static.set_mode(device_data, channel=1, output=True)

        # initialize dataframe with NaN values to store recorded values 
        df = pd.DataFrame(np.nan, index=range(DF_BUFFER_SIZE), columns=ALL_SIGNALS)
        index_counter = {column: 0 for column in ALL_SIGNALS} # to keep track of where the dataframe values have to be updated
        # check if the csv file already exists
        # if not, create one and write only the column names
        if not os.path.exists(CSV_FILENAME):
            pd.DataFrame(columns=ALL_SIGNALS).to_csv(CSV_FILENAME, mode="w", header=True, index=False)

        # start measurement loop on all 2 scope channels 
        count = 0
        while not stop_event.is_set():
            mux_control_signal = generate_mux_control_signal(count, num_of_bits=1) # num_of_bits = 1 for CD4053B since it has three 2:1 mux
            # output MUX control signals to already configured DIO pins 0 and 1 (3.3V)
            static.set_state(device_data, channel=0, value=mux_control_signal[0])
            static.set_state(device_data, channel=1, value=mux_control_signal[0])

            # measuring voltages at scope channels 1 and 2 (in Volts)
            ch1_voltage = scope.measure(device_data, channel=1)
            ch2_voltage = scope.measure(device_data, channel=2)

            # querying which signals are being fed through the MUX
            # TODO: change the 0 index back to account for MUX
            ch1_current_signal_name = CH1_SIGNALS[0]
            ch2_current_signal_name = CH2_SIGNALS[0]
            print(f'Currently measuring: {ch1_current_signal_name}: {ch1_voltage} and {ch2_current_signal_name}: {ch2_voltage}')

            # update the dataframe at the correct columns
            ch1_signal_index_to_append = index_counter[ch1_current_signal_name]
            ch2_signal_index_to_append = index_counter[ch2_current_signal_name]
            if ch1_signal_index_to_append < DF_BUFFER_SIZE:
                df.loc[ch1_signal_index_to_append, ch1_current_signal_name] = ch1_voltage
            if ch2_signal_index_to_append < DF_BUFFER_SIZE:
                df.loc[ch2_signal_index_to_append, ch2_current_signal_name] = ch2_voltage
            # increment index_counter of the signals that have just been recorded
            index_counter[ch1_current_signal_name] += 1
            index_counter[ch2_current_signal_name] += 1

            # append to csv once the dataframe buffer is "full", i.e no more NaN values
            if df.notna().all().all():
                df.to_csv(CSV_FILENAME, mode='a', header=False, index=False)
                # reinit the df and index_counter
                df = pd.DataFrame(np.nan, index=range(DF_BUFFER_SIZE), columns=ALL_SIGNALS)
                index_counter = {column: 0 for column in ALL_SIGNALS} 

            count = (count + 1) % 2 # multiplex to the next signal
            sleep(TIME_BETWEEN_MEASUREMENTS) # in seconds

# this will be executed in a separate thread
def digital_measure(device_data):

    print('digital_measure started')

    # defining constants
    CSV_FILENAME = TEST_RESULTS_DIR/f'test_PWM_{TEST_NUMBER}.csv'
    CSV_COLUMNS = ['t', 'FAN_PWM_LEFT', 'FAN_PWM_RIGHT']
    PWM_FREQ = 25e03 # 25 kHz 

    # initialize logic analyzer
    logic.open(device_data, sampling_frequency=PWM_FREQ*4)

    # configure DIO pins 14 and 15 as input to measure FAN_PWM_SIGNALS (should be 3.3V @ 25kHz)
    # NOTE: I tried configuring pulldown but the function yields the error "Invalid channel" but the code works fine without pulldown
    static.set_mode(device_data, channel=14, output=False)
    static.set_mode(device_data, channel=15, output=False)

    # setting up trigger for channels 14 and 15
    logic.trigger(device_data, enable=True, channel=14, rising_edge=True, timeout=10)
    logic.trigger(device_data, enable=True, channel=15, rising_edge=True, timeout=10)

    # write an empty DataFrame to csv
    if not os.path.exists(CSV_FILENAME):
        pd.DataFrame(columns=CSV_COLUMNS).to_csv(CSV_FILENAME, mode="w", header=True, index=False)

    while not stop_event.is_set():
        # Record from both channels
        buffer_1 = logic.record(device_data, channel=14)
        buffer_2 = logic.record(device_data, channel=15)
        print('Thread 2: done recording FAN_PWM signals')

        # time vector [µs]
        time_us = np.arange(len(buffer_1)) * 1e6 / logic.data.sampling_frequency

        csv_data = [time_us, buffer_1, buffer_2]

        # write data to file (without column headers)
        df = pd.DataFrame({"time_us": time_us, "FAN_PWM_LEFT": buffer_1, "FAN_PWM_RIGHT": buffer_2})
        # df = pd.DataFrame(csv_data, columns=CSV_COLUMNS)
        df.to_csv(CSV_FILENAME, header=False, index=False)

if __name__ == '__main__':
    try:
        # connect to the device
        device_data = device.open()

        """-----------------------------------"""
        # create 1 thread for each task
        t1 = threading.Thread(target=analog_measure, args=(device_data,), daemon=True)
        t2 = threading.Thread(target=digital_measure, args=(device_data,), daemon=True)

        t1.start()
        t2.start()
        # keep the main thread going to detect KeyboardInterrupt when Ctrl C is pressed, which
        # then will forcibly terminate the running threads       
        while True:
            sleep(0.1)

        """-----------------------------------"""

    # terminate the program when ctrl c is pressed
    except KeyboardInterrupt as e:
        print('Ctrl C was pressed, terminating ...')
        stop_event.set()
        t1.join()
        t2.join()
        # release all ressources
        logic.close(device.data)
        scope.close(device.data)
        device.close(device.data)

        print('All ressources closed')

    except error as e:
        print(e)
        # close the connection
        device.close(device.data)
