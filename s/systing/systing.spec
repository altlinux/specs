%define _unpackaged_files_terminate_build 1

Name: systing
Version: 1.31.14
Release: alt1
Summary: A libbpf based tracer to help figure out what an application is doing. 
License: MIT
Group: System/Kernel and hardware
Url: https://github.com/josefbacik/systing

ExcludeArch: i586
Source: %name-%version.tar
Source1: vendor.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
BuildRequires: libelf-devel
BuildRequires: zlib-devel
BuildRequires: gcc-c++
BuildRequires: clang
BuildRequires: llvm
BuildRequires: bpftool

Requires: bpftool

%description
%summary

%prep
%setup -a 1
%patch -p1
mkdir -p .cargo
cat >> .cargo/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source."git+https://github.com/libbpf/blazesym.git?rev=8705da0a8cec2bb27f897ac732e27121f9be7936#8705da0a"]
git = "https://github.com/libbpf/blazesym.git"
rev = "8705da0a8cec2bb27f897ac732e27121f9be7936"
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
%rust_build


%install
%rust_install

%check
%rust_test -- --skip root::tests::a_fifo_is_refused_without_being_opened --skip root::tests::a_plain_path_is_opened_only_if_it_is_a_regular_file --skip stack_recorder::tests::test_finish_inner_labels_a_live_process_whose_maps_cannot_be_read

%files
%doc *.md
%_bindir/%name

%changelog
* Sat Dec 19 2026 Pavel Shilov <zerospirit@altlinux.org> 1.31.14-alt1
- updated from 1.11.34 to 1.31.14

* Fri Jul 24 2026 Pavel Shilov <zerospirit@altlinux.org> 1.11.34-alt1
- Update to new version 1.11.34.

* Mon Jul 20 2026 Pavel Shilov <zerospirit@altlinux.org> 1.11.26-alt1
- Update to new version 1.11.26.

* Thu Jul 16 2026 Pavel Shilov <zerospirit@altlinux.org> 1.11.22-alt1
- Update to new version 1.11.22.

* Fri May 08 2026 Pavel Shilov <zerospirit@altlinux.org> 1.6.0-alt1
- Update to new version 1.6.0.

* Fri Apr 10 2026 Pavel Shilov <zerospirit@altlinux.org> 1.4.0-alt1
- Update to new version 1.4.0.

* Wed Feb 25 2026 Pavel Shilov <zerospirit@altlinux.org> 1.0.0-alt1
- initial build for Sisyphus
