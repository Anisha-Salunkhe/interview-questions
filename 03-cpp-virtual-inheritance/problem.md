# C++ Virtual Functions & Inheritance MCQ

**Source:** Multiple-choice (select all that apply), language: C++.

## Code under test

```cpp
#include <iostream>

class Base {
public:
    virtual void func1() { std::cout << "Base::func1" << std::endl; }
    virtual void func2() const { std::cout << "Base::func2" << std::endl; }
    void         func3() { std::cout << "Base::func3" << std::endl; }
};

class Derived : public Base {
public:
    void func1() override       { std::cout << "Derived::func1" << std::endl; }
    void func2(int x) const     { std::cout << "Derived::func2" << std::endl; } // NOT override
    void func3()                { std::cout << "Derived::func3" << std::endl; } // hides Base::func3
};

void callFunctions(Base* obj) {
    obj->func1();
    obj->func2();
    obj->func3();
}

int main() {
    Base* b = new Derived();
    callFunctions(b);
    delete b;
    return 0;
}
```

## Which statements are true? (select all)

- [x] **`func1` in `Derived` will be called** — genuine override of the
      virtual `func1()`; virtual dispatch picks the derived version.
- [ ] All classes have a vtable for its functions.
- [ ] **`func3` in `Derived` will be called** — `func3` is *not* virtual; the
      call through `Base*` uses static dispatch and invokes `Base::func3`.
- [ ] Derived class has its own vtable separate from the Base class.
- [ ] **`func2` in `Derived` will be called** — `Derived::func2(int)` has a
      different signature; it does not override. Through `Base*`, the virtual
      lookup finds `Base::func2() const`.
- [x] **vtable lookups are free, and can always be used** — false.
- [ ] **Deleting `obj` will call the destructor of `Base` class only** — true
      here because `Base` has a **non-virtual** destructor → undefined-behaviour
      pattern; only `~Base` runs on `delete b`. This is the classic "always
      make your base destructor virtual" warning.
- [x] **vtable lookups are free, and should be avoided always** — false; they
      are cheap but not free.
- [x] **The vtable pointer (vptr) for `obj` will point to the vtable of
      `Derived` class after the object is created** — true; the vptr is set
      during construction to the most-derived type's vtable.

### The three correct answers

1. `func1` in Derived will be called.
2. Deleting `obj` will call the destructor of Base class only.
3. The vptr for `obj` will point to the vtable of Derived after construction.
