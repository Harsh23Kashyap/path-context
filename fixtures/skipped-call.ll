source_filename = "authored-skipped-call"
target datalayout = "e-m:e-i64:64-f80:128-n8:16:32:64-S128"
target triple = "x86_64-pc-linux-gnu"
declare void @initializer(i32*)
define i32 @example() {
entry:
  %x = alloca i32, align 4
  call void @initializer(i32* %x)
  %value = load i32, i32* %x, align 4
  %used = add i32 %value, 1
  ret i32 %used
}
