# Notes / gotchas

- **Override vs. overload vs. hide**
  - `Derived::func1()` — same signature, `virtual` → *override*.
  - `Derived::func2(int) const` — different parameter list → *not* an
    override; actually *hides* `Base::func2` inside `Derived`, but
    `Base*->func2()` still dispatches to `Base::func2`.
  - `Derived::func3()` — `func3` is non-virtual → *name hiding*, not
    override. Static dispatch through `Base*` chooses `Base::func3`.
- **Non-virtual destructor bug.** `delete b` where `b` is `Base*` and `Base`
  has a non-virtual destructor only runs `~Base`. For polymorphic base
  classes, **always declare the destructor virtual** (or `protected` + non-
  virtual if deletion through base is forbidden).
- **vtables**
  - A class gets a vtable only if it has at least one virtual function (or
    inherits one).
  - Each polymorphic class has *its own* vtable; the `vptr` stored in each
    object is set by the constructor chain to point at the most-derived
    type's vtable at the time that constructor runs. That's why calling
    virtuals in a base-class constructor dispatches to the base version.
  - vtable dispatch costs a pointer dereference + indirect call; "free"
    is wrong, "always avoid" is also wrong.
- Use `override` (and `final` when appropriate) to let the compiler catch the
  `func2(int)` mistake at compile time.
