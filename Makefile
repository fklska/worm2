CC ?= cc
CFLAGS ?= -std=c11 -Wall -Wextra -O2

server-c: server.c
	$(CC) $(CFLAGS) -o server-c server.c

clean:
	rm -f server-c

.PHONY: clean
