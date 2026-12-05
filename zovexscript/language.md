# Language reference

> **Available since:** 0.1.0 · **Platforms:** Windows x64

## Types

| Type | Examples |
|---|---|
| `bool` | `true`, `false` |
| `int` | `42`, `-7` |
| `float` | `1.0`, `0.25` |
| `string` | `"hello"` (concatenate with `+`) |
| `vec2`, `vec3`, `vec4` | `vec3(0.0, 1.0, 0.0)`; components `.x .y .z .w`. Rotations are quaternions stored as `vec4`. |
| `entity` | `self`, `scene.find("Player")` |
| arrays | `[1, 2, 3]` |
| `struct` | user-defined records |

## Variables and constants

```zescript
const MAX_SPEED: float = 8.0;

fn main() {
    let a = 1.0;          // immutable
    let mut b = 2.0;      // mutable
    b += a;
    let mut v = vec3(1.0, 2.0, 3.0);
    v.x -= 1.0;           // compound assignment on components and fields
    log("b = " + str(b));
}
```

Conversions: `str(x)`, `int(x)`, `float(x)`.

## Functions and control flow

```zescript
fn fib(n: int) -> int {
    if n < 2 {
        return n;
    }
    return fib(n - 1) + fib(n - 2);
}

fn main() {
    let mut total = 0;
    for i in [1, 2, 3] {
        total += i;
    }
    let mut n = 0;
    while n < 3 {
        n += 1;
    }
    loop {
        break;
    }
    log(str(fib(10) + total + n));
}
```

## Structs and arrays

```zescript
struct Wave {
    count: int,
    delay: float,
}

fn main() {
    let w = Wave { count: 3, delay: 1.5 };
    let mut list = [1, 2];
    list.push(3);
    log(str(len(list)) + " " + str(w.count));
}
```

Array functions: `len`, `contains`, `push`, `pop`, `remove`, `clear`.

## Errors

```zescript
fn checked(x: float) -> float {
    if x < 0.0 {
        throw "negative input";
    }
    return sqrt(x);
}

fn main() {
    try {
        log(str(checked(-1.0)));
    } catch e {
        log("error: " + e);
    }
}
```

## Imports

```
import "scripts/lib/util.zescript" as util;
```

Then call `util.twice(2.0)`. Import paths are resolved inside the project.

## Keywords

`fn`, `let`, `mut`, `const`, `struct`, `component`, `import`, `as`, `if`, `else`, `while`, `for`, `in`, `loop`, `break`, `continue`, `return`, `try`, `catch`, `throw`, `true`, `false`, `self`.
