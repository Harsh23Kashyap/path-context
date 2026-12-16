source_filename = "authored-long-chain"
target datalayout = "e-m:e-i64:64-f80:128-n8:16:32:64-S128"
target triple = "x86_64-pc-linux-gnu"
define i32 @example() {
entry:
  %x = alloca i32, align 4
  br label %b1
b1:
  br label %b2
b2:
  br label %b3
b3:
  br label %b4
b4:
  br label %b5
b5:
  br label %b6
b6:
  br label %b7
b7:
  br label %b8
b8:
  %value = load i32, i32* %x, align 4
  %used = add i32 %value, 1
  ret i32 %used
}
