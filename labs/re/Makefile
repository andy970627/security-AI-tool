# 逆向練習題建置。僅在本機實驗環境使用。
# make        → 編譯全部到 bin/
# make clean  → 刪除 bin/
CC      ?= gcc
CFLAGS  ?= -O0 -fno-inline
BIN     := bin
LEVELS  := 1 2 3 4 5 6 7 8

all: $(addprefix $(BIN)/level,$(LEVELS))

$(BIN):
	mkdir -p $(BIN)

$(BIN)/level8: src/level8.c | $(BIN)
	$(CC) -O2 -s -o $@ $<

$(BIN)/level%: src/level%.c | $(BIN)
	$(CC) $(CFLAGS) -o $@ $<

clean:
	rm -rf $(BIN)

.PHONY: all clean
