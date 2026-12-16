source_filename = "authored-infeasible"
target datalayout = "e-m:e-i64:64-f80:128-n8:16:32:64-S128"
target triple = "x86_64-pc-linux-gnu"
define i32 @example() {
entry:
  %x = alloca i32, align 4
  %never = icmp eq i32 1, 2
  br i1 %never, label %read, label %done
read:
  %value = load i32, i32* %x, align 4
  %used = add i32 %value, 1
  ret i32 %used
done:
  ret i32 0
}
