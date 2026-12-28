%define _unpackaged_files_terminate_build 1

%def_with check

Name: atuin
Version: 18.29.0
Release: alt1

Summary: Magical shell history

License: MIT
Group: Shells
Url: https://github.com/atuinsh/atuin

# Source-url: https://github.com/atuinsh/atuin/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

Source1: %name-development-%version.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
BuildRequires: gcc-c++
BuildRequires: libssl-devel
BuildRequires: libsqlite3-devel

%ifarch loongarch64
# need to rebuild aws-lc-sys
BuildRequires: cmake rust-bindgen clang-devel
%endif

# rustc/LLVM exhausts the 32-bit address space while compiling on i586.
ExcludeArch: i586

%if_with check
BuildRequires: postgresql15
BuildRequires: postgresql15-server
BuildRequires: postgresql15-contrib
BuildRequires: git-core
BuildRequires: python3
BuildRequires: /dev/pts
%endif

%description
Atuin replaces your existing shell history with a SQLite database, and records
additional context for your commands. Additionally, it provides optional and
fully encrypted synchronization of your history between machines, via an Atuin
server.

%prep
%setup -a1

# Keep the upstream path dependency outside Cargo's replacement-registry
# directory, whose entries must contain .cargo-checksum.json.
mv vendor/axoasset axoasset
sed -i 's|path = "vendor/axoasset"|path = "axoasset"|' Cargo.toml

cat >.cargo/config <<EOF
[source.crates-io]
replace-with = "vendored-sources"
[source.vendored-sources]
directory = "vendor"
EOF
mkdir completions

%build
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
%rust_build
for sh in 'bash' 'fish' 'zsh'; do
    "target/release/atuin" gen-completions -s "$sh" -o completions/
done

%install
install -Dm 755 target/release/atuin -t %buildroot%_bindir
install -Dm 644 completions/atuin.bash %buildroot%_datadir/bash-completion/completions/atuin
install -Dm 644 completions/_atuin %buildroot%_datadir/zsh/site-functions/_atuin
install -Dm 644 completions/atuin.fish %buildroot%_datadir/fish/vendor_completions.d/atuin.fish

%check
# Release test profile needs debug assertions for upstream unit tests.
export CARGO_PROFILE_RELEASE_DEBUG_ASSERTIONS=true

export PG_BIN="/usr/bin"
export PG_DATA="$TMPDIR/pgdata"
export PG_PORT=54321

rm -rf "${PG_DATA}"
mkdir -p "${PG_DATA}"
chmod 700 "${PG_DATA}"

#Initiate the DB, log outside the data directory
mkdir -p logs

#Important: pipe and line break are combined in one command
echo "atuinpass" > "${TMPDIR}/pgpassfile"
"${PG_BIN}/initdb" -D "${PG_DATA}" -U "$(whoami)" --no-locale --pwfile="${TMPDIR}/pgpassfile" 2>&1 | tee logs/initdb.log
rc=$?
rm -f "${TMPDIR}/pgpassfile"
if [ $rc -ne 0 ]; then
    echo "Ошибка initdb."
    cat logs/initdb.log
    exit 1
fi

#Setting up configs
cat <<EOF > "${PG_DATA}/postgresql.conf"
listen_addresses = 'localhost'
port = ${PG_PORT}
unix_socket_directories = '${PG_DATA}'
EOF

# db_password_file test requires real password authentication.
cat <<EOF > "${PG_DATA}/pg_hba.conf"
local all all password
host all all 127.0.0.1/32 password
host all all ::1/128 password
EOF

#Launch Pg
if ! "${PG_BIN}/pg_ctl" -D "${PG_DATA}" -l logs/start.log start; then
    echo "=== ОШИБКА ЗАПУСКА POSTGRESQL ==="
    [ -f logs/start.log ] && cat logs/start.log || echo "(Лог-файл не создан.)"
    echo "=== Проверка порта ${PG_PORT} ==="
    ss -tulpn | grep ":${PG_PORT}" || true
    ls -lad "${PG_DATA}"
    exit 1
fi

#Waiting for readiness
for i in {1..10}; do
    if "${PG_BIN}/pg_isready" -h localhost -p "${PG_PORT}"; then
        break
    fi
    sleep 2
done

#Create a test database
PGPASSWORD=atuinpass "${PG_BIN}/createdb" -h 127.0.0.1 -p "${PG_PORT}" atuin

#Exporting environment variable for tests
export ATUIN_DB_URI="postgres://$(whoami):atuinpass@127.0.0.1:${PG_PORT}/atuin"

# Limit test threads so parallel daemons stay below the per-user inotify
# instances limit (max_user_instances, 128 by default).
# guard_restores_on_drop shares the global eraser with other unit tests in the
# same process, while upstream runs tests isolated with nextest.
# PTY stress and zombie reaping tests are timing-sensitive under hasher load.
%rust_test -- --test-threads=4 \
    --skip a_stalled_client_does_not_wedge_the_socket_server \
    --skip a_helper_that_has_exited_is_reaped_by_the_next_copy \
    --skip command::client::wrapped::player::terminal::guard::tests::guard_restores_on_drop || \
    ( "${PG_BIN}/pg_ctl" -D "${PG_DATA}" stop && exit 1 )

#Stop Pg
"${PG_BIN}/pg_ctl" -D "${PG_DATA}" stop

%files
%_bindir/atuin
%_datadir/bash-completion/completions/atuin
%_datadir/fish/vendor_completions.d/atuin.fish
%_datadir/zsh/site-functions/_atuin
%doc LICENSE

%changelog
* Mon Dec 28 2026 Alexander Makeenkov <amakeenk@altlinux.org> 18.29.0-alt1
- new version 18.29.0

* Wed Sep 30 2026 Boris Yumankulov <boria138@altlinux.org> 18.23.0-alt1
- new version 18.23.0

* Thu Aug 20 2026 Boris Yumankulov <boria138@altlinux.org> 18.19.0-alt1
- new version 18.19.0 (ALT bug: 60179)
- build with system sqlite
- drop external bash-preexec dependency and use the bundled version

* Wed Apr 29 2026 Boris Yumankulov <boria138@altlinux.org> 18.16.0-alt1
- new version 18.16.0

* Mon Apr 20 2026 Ilya Sorochan <k0tran@altlinux.org> 18.15.2-alt1
- new version 18.15.2

* Sat Apr 11 2026 Boris Yumankulov <boria138@altlinux.org> 18.13.6-alt1
- new version 18.13.6

* Wed Feb 18 2026 Boris Yumankulov <boria138@altlinux.org> 18.12.1-alt1
- new version 18.12.1

* Mon Feb 02 2026 Ilya Sorochan <k0tran@altlinux.org> 18.11.0-alt2
- fix FTBFS on loongarch64

* Fri Jan 23 2026 Boris Yumankulov <boria138@altlinux.org> 18.11.0-alt1
- new version 18.11.0

* Sun Oct 26 2025 Boris Yumankulov <boria138@altlinux.org> 18.10.0-alt1
- new version 18.10.0
- add requires to bash-preexec (ALT bug: 56351)

* Tue Sep 09 2025 Boris Yumankulov <boria138@altlinux.org> 18.8.0-alt1
- new version 18.8.0

* Sat May 10 2025 Boris Yumankulov <boria138@altlinux.org> 18.6.1-alt1
- new version 18.6.1

* Mon Apr 21 2025 Boris Yumankulov <boria138@altlinux.org> 18.5.0-alt1
- new version 18.5.0
- enable check thanks @xeno for code

* Sat Apr 12 2025 Boris Yumankulov <boria138@altlinux.org> 18.4.0-alt1
- initial build for ALT Sisyphus
