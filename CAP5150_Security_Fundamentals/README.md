# CAP5150 - Foundations of Computer Security and Privacy
In this folder, you will find the materials used in my Final Report for this class, where I researched Malware Analysis and Obfuscation Packing from a beginner perspective.

## Build

Requires `gcc` and `python3`.

### make (within the `packer_project_code` folder)

This produces two binaries:
- `payload_unpacked`-> the benign target program
- `packed_binary` -> the XOR-packed version, which decodes and runs `payload_unpacked` entirely in memory at runtime

Binaries are not committed to this repo; run `make` to regenerate them.

To clean up the generated binaries, run `make clean`.
