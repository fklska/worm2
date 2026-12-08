CC ?= cc
CFLAGS ?= -std=c11 -Wall -Wextra -O2
HARDEN ?= -O2 -pipe -fstack-protector-strong -D_FORTIFY_SOURCE=2 -fPIE \
	-fvisibility=hidden -ffunction-sections -fdata-sections \
	-fno-asynchronous-unwind-tables -fno-unwind-tables -fno-ident

server-c: server.c
	$(CC) $(CFLAGS) -o server-c server.c

release: server.c
	mkdir -p dist
	$(CC) -std=c11 -Wall -Wextra $(HARDEN) -static -s \
		-Wl,-z,relro,-z,now -Wl,--build-id=none -Wl,--gc-sections \
		-o dist/server-c server.c
	sha256sum dist/server-c | sed 's#dist/##' > dist/server-c.sha256

clean:
	rm -rf server-c dist

.PHONY: clean release
