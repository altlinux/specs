%define _unpackaged_files_terminate_build 1
%def_with check
%define src_dir mcp-tool-server
%define skill_src drawio-skill

Name: drawio-mcp
Version: 1.15.3
Release: alt1
Summary: Official draw.io MCP server for LLMs with the drawio agent skill
License: AGPL-3.0-only
Group: Development/Tools
Url: https://github.com/jgraph/drawio-mcp
Vcs: https://github.com/jgraph/drawio-mcp
BuildArch: noarch

Source0: %name-%version.tar
Source1: shared.tar
Source2: node_modules.tar
Source3: drawio-skill.tar
Patch0: %name-%version-alt.patch
Patch1: drawio-skill-%version-alt.patch

Requires: node >= 18.14.1
AutoProv: no
AutoReq: yes, nonodejs
Provides: npm(@drawio/mcp) = %EVR

BuildRequires(pre): rpm-macros-nodejs
BuildRequires: node

%description
drawio-mcp is the official draw.io MCP server: it lets an LLM agent
create and edit draw.io diagrams from XML, CSV and Mermaid sources and
opens them in the draw.io editor. The package ships the tool server,
the drawio agent skill and the drawio-mcp-skill helper that links the
skill into Claude Code, Codex and OpenCode.
Exporting diagrams to images and ELK auto-layout need the draw.io
desktop CLI; install the drawio-desktop package to provide it.

%prep
%setup -a1 -a2 -a3
cd %src_dir
%patch0 -p1
cd -
cd %skill_src
%patch1 -p1
cd -

%build
cd %src_dir
node -p "require('./package.json').scripts['copy-shared']" | sh
cd -

%install
mkdir -p %buildroot%nodejs_sitelib/@drawio/mcp/
cp -a %src_dir/src %src_dir/vendor %src_dir/package.json \
    %buildroot%nodejs_sitelib/@drawio/mcp/
cp -a %src_dir/node_modules %buildroot%nodejs_sitelib/@drawio/mcp/
mkdir -p %buildroot%_bindir
ln -sr %buildroot%nodejs_sitelib/@drawio/mcp/src/index.js \
    %buildroot%_bindir/drawio-mcp
mkdir -p %buildroot%_datadir/%name/skills/
cp -a %skill_src %buildroot%_datadir/%name/skills/drawio
install -D -m755 %src_dir/drawio-mcp-skill \
    %buildroot%_bindir/drawio-mcp-skill
ln -fs %_licensedir/AGPL-3.0-only COPYING

%check
sh %src_dir/alt-check.sh %src_dir %buildroot%_bindir \
    %buildroot%_datadir/%name/skills/drawio

%files
%_bindir/drawio-mcp
%_bindir/drawio-mcp-skill
%nodejs_sitelib/@drawio/mcp/
%_datadir/%name/skills/
%doc --no-dereference COPYING
%doc %src_dir/README.md %src_dir/README.ALT.md

%changelog
* Fri Dec 25 2026 Alexandr Shashkin <dutyrok@altlinux.org> 1.15.3-alt1
- Initial build for ALT Sisyphus.
