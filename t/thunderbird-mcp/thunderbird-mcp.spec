%define _unpackaged_files_terminate_build 1
%def_with check

Name: thunderbird-mcp
Version: 0.11.0
Release: alt1

Summary: MCP server for Thunderbird
License: MIT
Group: Networking/Mail
Url: https://github.com/TKasperczyk/thunderbird-mcp
VCS: https://github.com/TKasperczyk/thunderbird-mcp.git
ExclusiveArch: %thunderbird_arches

Source: %name-%version.tar

Requires: node >= 18
Requires: thunderbird >= 128

BuildRequires(pre): rpm-macros-thunderbird
BuildRequires: node >= 22
BuildRequires: zip

%if_with check
BuildRequires: /dev/pts
BuildRequires: /proc
BuildRequires: git-core
BuildRequires: unzip
%endif

%description
Provide MCP access to Thunderbird email, contacts, and calendars.
Install the included XPI from Thunderbird's Add-ons Manager.
Restart Thunderbird to load the extension.
Use the thunderbird-mcp command as the MCP client's stdio bridge.

%prep
%setup

%build
bash scripts/build.sh

%install
install -Dm755 mcp-bridge.cjs %buildroot%_datadir/thunderbird-mcp/mcp-bridge.cjs
install -Dm644 package.json %buildroot%_datadir/thunderbird-mcp/package.json
install -Dm644 dist/thunderbird-mcp.xpi \
  %buildroot%_datadir/thunderbird-mcp/thunderbird-mcp.xpi
mkdir -p %buildroot%_bindir
cat >%buildroot%_bindir/thunderbird-mcp <<'EOF'
#!/bin/sh
exec %_bindir/node "%_datadir/thunderbird-mcp/mcp-bridge.cjs" "$@"
EOF
chmod 755 %buildroot%_bindir/thunderbird-mcp

%check
node --test test/*.cjs

%files
%doc LICENSE README.md
%_bindir/thunderbird-mcp
%_datadir/thunderbird-mcp/

%changelog
* Tue Dec 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.11.0-alt1
- Package the Thunderbird extension and MCP bridge for ALT Linux.
