%global _unpackaged_files_terminate_build 1
%global import_path github.com/androsmeda/incus-mcp
%def_with check

Name: incus-mcp
Version: 0.2.0
Release: alt1
Summary: MCP server for Incus
License: MIT
Group: Development/Other
URL: https://github.com/androsmeda/incus-mcp
VCS: https://github.com/androsmeda/incus-mcp

Source: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang

%description
incus-mcp is an MCP server for Incus. It lets an MCP client read an Incus
server or cluster (instances, snapshots, profiles, networks, storage,
images, projects, operations and warnings) and change it in two steps:
a plan that shows what would change, then one apply. It runs over stdio
or over HTTP behind a gateway.

%prep
%setup -a1

%build
export BUILDDIR=$PWD/.gopath
export IMPORT_PATH=%import_path
export GOPATH=$BUILDDIR:%go_path
export GOFLAGS=-mod=vendor
export GOPROXY=off
export GOTOOLCHAIN=local
export LDFLAGS="-X main.version=%version"
%golang_prepare
cd "$BUILDDIR/src/$IMPORT_PATH"
%golang_build .

%install
install -Dm 0755 .gopath/bin/%name %buildroot%_bindir/%name

%check
export BUILDDIR=$PWD/.gopath
export IMPORT_PATH=%import_path
export GOPATH=$BUILDDIR:%go_path
export GOFLAGS=-mod=vendor
export GOPROXY=off
export GOTOOLCHAIN=local
cd "$BUILDDIR/src/$IMPORT_PATH"
%gotest ./...

%files
%_bindir/%name

%changelog
* Thu Dec 10 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.0-alt1
- Initial build for ALT Linux.
