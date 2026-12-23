%global _unpackaged_files_terminate_build 1
%global __find_debuginfo_files %nil

Name: typescript-go
Version: 7.0.2
Release: alt2

Summary: Native port of the TypeScript compiler and toolset (tsgo)
License: Apache-2.0
Group: Development/Tools
Url: https://github.com/microsoft/typescript-go
Vcs: https://github.com/microsoft/typescript-go.git

ExclusiveArch: %go_arches

Source: %name-%version.tar
Source1: %name-%version-vendor.tar

BuildRequires(pre): rpm-build-golang
BuildRequires: golang

Provides: tsgo = %EVR

%description
tsgo is a native port of the TypeScript compiler (tsc) and language
server to Go, developed by Microsoft as the basis of TypeScript 7.
It provides much faster type checking and editor responsiveness while
staying compatible with the JavaScript implementation of TypeScript.

The package installs the tsgo binary, a drop-in replacement for tsc
that also provides an LSP server (tsgo --lsp).

%package noembed
Summary: Native TypeScript compiler for use with external declarations
Group: Development/Tools

%description noembed
tsgo-noembed is a build of the native TypeScript compiler for projects
that provide their own standard library declarations.

The compiler reads lib.d.ts and the other standard library declarations
from the directory containing the tsgo-noembed binary.

%prep
%setup -a1

%build
export GOFLAGS="-mod=vendor -trimpath"
go build -ldflags='-s -w' -o built/tsgo ./cmd/tsgo
go build -tags=noembed -ldflags='-s -w' -o built/tsgo-noembed ./cmd/tsgo

%install
install -Dpm0755 built/tsgo %buildroot%_bindir/tsgo
install -Dpm0755 built/tsgo-noembed %buildroot%_prefix/libexec/typescript-go/tsgo-noembed

%check
built/tsgo --version
mkdir built/test-noembed
cp built/tsgo-noembed internal/bundled/libs/lib*.d.ts built/test-noembed/
echo 'declare const externalLibraryMarker: number;' >> built/test-noembed/lib.dom.d.ts
echo 'const value: number = externalLibraryMarker;' > built/test-noembed/check.ts
built/test-noembed/tsgo-noembed --ignoreConfig --noEmit built/test-noembed/check.ts

%files
%doc README.md LICENSE NOTICE.txt
%_bindir/tsgo

%files noembed
%doc README.md LICENSE NOTICE.txt
%_prefix/libexec/typescript-go

%changelog
* Sat Dec 05 2026 Grant Makyan <karonus@altlinux.org> 7.0.2-alt2
- Add a compiler subpackage for projects with custom TypeScript declarations.

* Wed Aug 19 2026 Anton Farygin <rider@altlinux.org> 7.0.2-alt1
- Initial build for Sisyphus.
