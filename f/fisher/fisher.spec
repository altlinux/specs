%define _unpackaged_files_terminate_build 1

%def_without check

Name: fisher
Version: 4.4.8
Release: alt1

Summary: A plugin manager for Fish
License: MIT
Group: Development/Other
Url: https://git.io/fisher
Vcs: https://github.com/jorgebucaran/fisher
BuildArch: noarch


Source: %name-%version.tar

Requires: fish

BuildRequires: fish

%description
Take control of functions, completions, bindings, and snippets from the
command line. Unleash your shell's true potential, perfect your prompt,
and craft repeatable configurations across different systems
effortlessly. Fisher's zero impact on shell startup keeps your shell
zippy and responsive. No gimmicks, just smooth sailing!

- Fisher is 100% pure-Fish, making it easy to contribute or modify.
- Scorching fast concurrent plugin downloads that'll make you question
  reality.
- Zero configuration needed - we're not kidding!
- Oh My Fish! plugins supported too.

%prep
%setup

%install
install -Dm0644 completions/fisher.fish %buildroot%_datadir/fish/vendor_completions.d/fisher.fish
install -Dm0644 functions/fisher.fish %buildroot%_datadir/fish/vendor_functions.d/fisher.fish

%check
fish tests/fisher.fish

%files
%doc README.md LICENSE.md
%_datadir/fish/vendor_completions.d/fisher.fish
%_datadir/fish/vendor_functions.d/fisher.fish

%changelog
* Mon Dec 07 2026 Sergey Zhidkih <rx1513@altlinux.org> 4.4.8-alt1
- Initial build.
