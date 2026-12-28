Name: makefile-lsp
Version: 0.3.1
Release: alt1

Summary: Language Server Protocol implementation for Makefiles
License: Apache-2.0
Group: Development/Other
URL: https://github.com/jelmer/makefile-lsp
VCS: https://github.com/jelmer/makefile-lsp

Source0: %name-%version.tar
Source1: crates.tar

BuildRequires: rust-cargo /proc

%description
makefile-lsp is a Language Server Protocol implementation for Makefiles.
It offers diagnostics, formatting, completion, navigation, refactoring and
semantic highlighting for GNU Make files, and ships a makefile-lsp command
line utility that can check and format Makefiles.

%prep
%setup -a1
%ifdef bootstrap
cargo vendor
tar cf %SOURCE1 .cargo vendor
%endif

%build
cargo build --release --offline

%check
# ALT's /bin/sh is bash, but these upstream unit tests assert the exact sh -n
# diagnostics of dash, so they cannot pass here; skip just those and keep the
# rest of the test suite.
cargo test --offline -- \
    --skip shell_check::tests::test_continuation_line_keeps_second_tab \
    --skip shell_check::tests::test_oneshell_bsd_make \
    --skip shell_check::tests::test_oneshell_error_range \
    --skip shell_check::tests::test_oneshell_heredoc \
    --skip shell_check::tests::test_oneshell_split_if \
    --skip shell_check::tests::test_oneshell_unterminated \
    --skip shell_check::tests::test_unexpected_token \
    --skip shell_check::tests::test_unterminated_if

%install
install -pm0755 -D target/release/makefile-lsp %buildroot%_bindir/makefile-lsp

%files
%doc README.md
%_bindir/makefile-lsp

%changelog
* Mon Dec 28 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.3.1-alt1
- initial build

