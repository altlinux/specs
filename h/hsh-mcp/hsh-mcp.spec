%define _unpackaged_files_terminate_build 1
%define pypi_name hsh-mcp
%define module_name hsh_mcp

%def_with check

Name: %pypi_name
Version: 0.2.2
Release: alt1

Summary: A secure isolated environment for an AI assistant

License: GPLv2+
Group: Development/Other
URL: https://altlinux.space/manowar/hsh-mcp
VCS: https://altlinux.space/manowar/hsh-mcp

Source: %name-%version.tar

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(setuptools) python3(wheel)

BuildArch: noarch

Requires: python3-module-%pypi_name = %version-%release

%if_with check
BuildRequires: git
BuildRequires: python3-module-zeromcp
%endif

%description
An MCP server that gives an AI assistant a secure isolated environment:
a Hasher chroot (called a "subspace") where the agent can write and build
the code on its own, install software from Sisyphus, and cooperate with
the user on the project files via Git.

This package contains the hsh-mcp command line utility.

%package -n python3-module-%pypi_name
Group: Development/Python3
Summary: A secure isolated environment for an AI assistant: Python module
BuildArch: noarch
Requires: python3 >= 3.11
Requires: python3-module-zeromcp >= 1.10.3
Requires: hasher

%description -n python3-module-%pypi_name
An MCP server that gives an AI assistant a secure isolated environment:
a Hasher chroot (called a "subspace") where the agent can write and build
the code on its own, install software from Sisyphus, and cooperate with
the user on the project files via Git.

This package contains Python module '%module_name'.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%if_with check
%check
# There seems to be a BUG in the way pyproject_run_pytest runs
# the tests: if the code being tested accesses a data file via
# the importlib.resources API the corresponding file is read
# from the current directory -- not from the wheel package that
# was installed. In order to avoid such a trick we move the
# module directory to the new location, where importlib can't
# find them in order to really check the code and the data that
# were packaged into the resulting wheel package.
mv %module_name %module_name.bak
%pyproject_run_pytest
%endif

%files
%doc README.md README.rus.md hsh-mcp.png
%_bindir/%pypi_name

%files -n python3-module-%pypi_name
%python3_sitelibdir/%module_name
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Wed Dec 16 2026 Paul Wolneykien <manowar@altlinux.org> 0.2.2-alt1
- The instructions now warn that subspace is not persistent.
- Swtich all tools to the plain text report result format.
- Drop the unused `depth` parameter of `syncback`.
- Display help/skill index if "help"/"index" or the empty string
  is passed.
- List the help subjects with their headings.
- Add the `skill` tool with some skills knowledge base.

* Fri Dec 11 2026 Paul Wolneykien <manowar@altlinux.org> 0.2.1-alt1
- Fix: Text-or-binary file detection with magic turned off.
- Fixed syncing of a shallow user-space repository into the subspace.

* Wed Dec 09 2026 Paul Wolneykien <manowar@altlinux.org> 0.2.0-alt2
- Fix: Require versioned python3-module-zeromcp package.

* Wed Dec 09 2026 Paul Wolneykien <manowar@altlinux.org> 0.2.0-alt1
- The new interactive text file Editor tool set.
- Paint the --version emblem in color on a color terminal!
- New `help` tool showing built-in help pages on various topics
  ("editor", "gear", "debug").
- Switch all related tools to PCRE regular expression syntax.
- Fix: Defer the Hasher env reading until the chroot initialization.
- List agent's branches with `gitinfo` tool and make it possible to
  sync them into subspace (as a sort of agent's backup).
- Make the `branch` param mandatory for `subsync` and `syncback`
  tools (i. e. one branch at a time).
- Make `install` write the log to `/.in/install.log` and output a
  short report about that.
- Make the `grep` tool accept both a literally string and a sed-like
  regexp form.
- Make `grep` additional parameter order be the same as in `view`.
- Fix: When accessing files with scripts, exclude STDERR stream.
- `view` and `grep`: Rraise the exception if the file looks like
  a binary.
- Use `file -bi` (a MIME-type) to detect if the file is binary.
- Fixed newline in log dumps before "=== END ===".
- Fix: Make %pyproject_run_pytest to really test the wheel.

* Sun Dec 06 2026 Paul Wolneykien <manowar@altlinux.org> 0.1.1-alt1
- Fix: Add pagination to the `find_packages` tool.

* Wed Nov 18 2026 Paul Wolneykien <manowar@altlinux.org> 0.1.0-alt1
- Initial build for Sisyphus.
