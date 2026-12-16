source_filename = "authored-initialized"
target datalayout = "e-m:e-i64:64-f80:128-n8:16:32:64-S128"
target triple = "x86_64-pc-linux-gnu"
define i32 @example() {
entry:
  %x = alloca i32, align 4
  store i32 7, i32* %x, align 4
  %value = load i32, i32* %x, align 4
  %used = add i32 %value, 1
  ret i32 %used
}
