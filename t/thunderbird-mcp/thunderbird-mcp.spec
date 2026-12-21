%define _unpackaged_files_terminate_build 1
%def_with check

%define thunderbird_extensionsdir %_libdir/thunderbird/extensions

Name: thunderbird-mcp
Version: 0.11.0
Release: alt2

Summary: MCP server for Thunderbird
License: MIT
Group: Networking/Mail
Url: https://github.com/TKasperczyk/thunderbird-mcp
VCS: https://github.com/TKasperczyk/thunderbird-mcp.git
ExclusiveArch: %thunderbird_arches

Source: %name-%version.tar
Patch: %name-%version-alt.patch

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
Thunderbird loads the extension automatically on its next start.
Use the thunderbird-mcp command as the MCP client's stdio bridge.

%prep
%setup
%autopatch -p1

%build
bash scripts/build.sh

%install
install -Dm755 mcp-bridge.cjs %buildroot%_datadir/thunderbird-mcp/mcp-bridge.cjs
install -Dm644 package.json %buildroot%_datadir/thunderbird-mcp/package.json
install -Dm644 dist/thunderbird-mcp.xpi \
  %buildroot%_datadir/thunderbird-mcp/thunderbird-mcp.xpi
mkdir -p %buildroot%thunderbird_extensionsdir
ln -s %_datadir/thunderbird-mcp/thunderbird-mcp.xpi \
  %buildroot%thunderbird_extensionsdir/thunderbird-mcp@tkasperczyk.dev.xpi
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
%dir %thunderbird_extensionsdir
%thunderbird_extensionsdir/thunderbird-mcp@tkasperczyk.dev.xpi

%changelog
* Mon Dec 21 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.11.0-alt2
- Load the add-on automatically the next time Thunderbird starts.
- Let your assistant edit the subject and text of a new message
  and leave the compose window open for your review.
- Find mail by folder type or email address, show unanswered
  messages and follow conversations across folders.
- Show selected message details and links in search results.
- Count matching messages, including how many are
  unread, starred or marked as answered.
- Preview a filter on up to 1,000 message headers before saving it.
- Let your assistant read the message in a tab, switch between
  tabs and open, sort or close them.
- Add the "Allow profile configuration" option to let your assistant
  preview and change themes, folder views, signatures and other settings.
- Let your assistant use this permission to set up mail accounts,
  add sender addresses and configure calendars. Require contact
  write access as well to create local address books.
- Keep password and sign-in code prompts in Thunderbird.
- Block folder moves between accounts because Thunderbird
  may only copy the folder (Closes: 61973).

* Tue Dec 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.11.0-alt1
- Package the Thunderbird extension and MCP bridge for ALT Linux.
