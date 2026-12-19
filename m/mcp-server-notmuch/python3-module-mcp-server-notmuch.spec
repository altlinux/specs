
%define _unpackaged_files_terminate_build 1
%define pypi_name mcp-server-notmuch

%def_with check

Name:    %pypi_name
Version: 3.0.0
Release: alt1

Summary: Read-first MCP server for a local notmuch mail database
License: MIT
Group:   Development/Python3
URL:     https://github.com/hgn/mcp-server-notmuch
VCS:     https://github.com/hgn/mcp-server-notmuch.git
BuildArch: noarch

Source: %name-%version.tar
Patch:  %name-%version-%release.patch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-devel
BuildRequires: python3(hatchling)
BuildRequires: python3(html2text)
BuildRequires: python3(mcp)

%if_with check
BuildRequires: python3(pytest)

BuildRequires: python3(jsonschema)
BuildRequires: python3(PIL)
BuildRequires: python3(ruff)

BuildRequires: notmuch
BuildRequires: pandoc
BuildRequires: /usr/bin/pdftotext
%endif

# Provide module-like name for PyPi mapping
Provides: python3-module-%pypi_name

Requires: notmuch
Requires: python3(PIL)
Requires: pandoc
Requires: /usr/bin/pdftotext

%description
An MCP server that exposes a local notmuch email database to
an LLM client such as Claude. It is read-first: searching,
reading, and understanding mail is always available; writing
anything (drafts, tags, exported files) requires an explicit
opt-in flag and is confined to clearly bounded locations.

It never sends mail. There is no send capability anywhere in
this codebase, in any mode, with any flag. Drafts are written
to a local maildir for you to review and send yourself in a
real mail client.

%prep
%setup
%autopatch -p1

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -vra

%files
%doc *.md
%_bindir/%pypi_name
%python3_sitelibdir_noarch/mcpnotmuch/
%python3_sitelibdir_noarch/%{pyproject_distinfo %pypi_name}

%changelog
* Sat Dec 19 2026 Ivan A. Melnikov <iv@altlinux.org> 3.0.0-alt1
- Initial build for Sisyphus.
