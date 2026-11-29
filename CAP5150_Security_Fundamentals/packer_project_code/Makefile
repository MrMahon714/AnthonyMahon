CC = gcc

all: packed_binary data_unpacked.bin data_packed.bin

payload_unpacked: payload.c
	$(CC) -O0 -o payload_unpacked payload.c

packed_data.h: payload_unpacked packer_gen.py
	python3 packer_gen.py

packed_binary: stub.c packed_data.h
	$(CC) -O0 -no-pie -o packed_binary stub.c

data_unpacked.bin: payload_unpacked
	objcopy -O binary --only-section=.data payload_unpacked data_unpacked.bin

data_packed.bin: packed_binary
	objcopy -O binary --only-section=.data packed_binary data_packed.bin

clean:
	rm -f payload_unpacked packed_binary packed_data.h data_unpacked.bin data_packed.bin

.PHONY: all clean
