var MyModules = (function Manager() {
  var modules = {};

  function define(name, deps, impl) {
    for (var i = 0; i < deps.length; i++) {
      deps[i] = modules[deps[i]];
    }
    modules[name] = impl.apply(impl, deps);
    // console.log(modules[name]);
  }

  function get(name) {
    return modules[name];
  }
  function getM() {
    return modules;
  }

  return {
    define: define,
    get: get,
    getM: getM,
  };
})();
MyModules.define("bar", [], function () {
  function hello(who) {
    return "Let me introduce: " + who;
  }

  return {
    hello: hello,
  };
});

MyModules.define("foo", ["bar"], function (bar) {
  var hungry = "hippo";

  function awesome() {
    console.log(bar.hello(hungry).toUpperCase());
  }

  return {
    awesome: awesome,
  };
});

var bar = MyModules.get("bar");
var foo = MyModules.get("foo");
console.log(foo);

// console.log(bar.hello("hippo")); // Let me introduce: hippo

// foo.awesome(); // LET ME INTRODUCE: HIPPO
