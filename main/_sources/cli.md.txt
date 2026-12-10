# Command Line Interface Tools

The following command line tools are available in the when the optional `cli` dependency is installed.

```bash
pip install pyadi-bench[cli]
```

There are two command line tools available:
- [`pyadi-benchiio`](#pyadi-benchiiocli) - A command line tool for interfacing with libiio devices.
- [`pyadi-bench`](#pyadibenchcli) - A command line tool for querying VISA based instruments.

## Keysight DMX

One of the main use cases for the CLI pyadi-bench tools is to support the Keysight Device Manager eXpert (DMX) software. The DMX software is a tool for managing and configuring Keysight instruments. The `pyadi-bench` CLI tool provides a way for the DMX software to communicate with pyadi-bench instruments and devices.

Since the DMX software uses single commands to perform data capture and data generation this required additional infrastructure specifically for IIO based systems. IIO based systems do not maintain persistent buffer when leveraging custom data vectors through DMA channels. Essentially, when the contexts are closed the buffers clear and the IIO based system will revert back to the DDS data generation state. To solve this problem a backend server was implemented to maintain these buffers that is controlled by the `pyadi-benchiio` CLI tool. See the [pyadi-benchiio](#pyadi-benchiiocli) section for more information.


## Reference APIs

(pyadi-benchiiocli)=
```{eval-rst}
.. click:: adibench.cli.iiotools:cli
   :prog: pyadi-benchiio
   :nested: full


```

---

(pyadibenchcli)=
```{eval-rst}
.. click:: adibench.cli.visatools:cli
   :prog: pyadi-bench
   :nested: full


```
