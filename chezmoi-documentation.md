This file is a merged representation of a subset of the codebase, containing specifically included files, combined into a single document by Repomix.
The content has been processed where content has been compressed (code blocks are separated by ⋮---- delimiter), security check has been disabled.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Only files matching these patterns are included: **/docs/reference/**/*.md, **docs/user-guide/**/*.md, **/README.md
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Content has been compressed - code blocks are separated by ⋮---- delimiter
- Security check has been disabled - content may contain sensitive information
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
```
assets/
  chezmoi.io/
    docs/
      reference/
        command-line-flags/
          common.md
          developer.md
          global.md
          index.md
        commands/
          add.md
          age-keygen.md
          age.md
          apply.md
          archive.md
          cat-config.md
          cat.md
          cd.md
          chattr.md
          completion.md
          data.md
          decrypt.md
          destroy.md
          diff.md
          docker.md
          doctor.md
          dump-config.md
          dump.md
          edit-config-template.md
          edit-config.md
          edit-encrypted.md
          edit.md
          encrypt.md
          execute-template.md
          forget.md
          generate.md
          git.md
          help.md
          ignored.md
          import.md
          index.md
          init.md
          license.md
          list.md
          manage.md
          managed.md
          merge-all.md
          merge.md
          purge.md
          re-add.md
          remove.md
          rm.md
          secret.md
          source-path.md
          ssh.md
          state.md
          status.md
          target-path.md
          unmanage.md
          unmanaged.md
          update.md
          upgrade.md
          verify.md
        configuration-file/
          editor.md
          hooks.md
          index.md
          interpreters.md
          pinentry.md
          textconv.md
          umask.md
          warnings.md
        special-directories/
          chezmoidata.md
          chezmoiexternals.md
          chezmoiscripts.md
          chezmoitemplates.md
          index.md
        special-files/
          chezmoi-format-tmpl.md
          chezmoidata-format.md
          chezmoiexternal-format.md
          chezmoiignore.md
          chezmoiremove.md
          chezmoiroot.md
          chezmoiversion.md
          index.md
        templates/
          1password-functions/
            index.md
            onepassword.md
            onepasswordDetailsFields.md
            onepasswordDocument.md
            onepasswordItemFields.md
            onepasswordRead.md
          aws-secrets-manager-functions/
            awsSecretsManager.md
            awsSecretsManagerRaw.md
            index.md
          azure-key-vault-functions/
            azureKeyVault.md
          bitwarden-functions/
            bitwarden.md
            bitwardenAttachment.md
            bitwardenAttachmentByRef.md
            bitwardenFields.md
            bitwardenSecrets.md
            index.md
            rbw.md
            rbwFields.md
          dashlane-functions/
            dashlaneNote.md
            dashlanePassword.md
            index.md
          doppler-functions/
            doppler.md
            dopplerProjectJson.md
            index.md
          ejson-functions/
            ejsonDecrypt.md
            ejsonDecryptWithKey.md
            index.md
          functions/
            abortEmpty.md
            comment.md
            completion.md
            decrypt.md
            deleteValueAtPath.md
            encrypt.md
            ensureLinePrefix.md
            eqFold.md
            exec.md
            findExecutable.md
            findOneExecutable.md
            fromIni.md
            fromJson.md
            fromJsonc.md
            fromToml.md
            fromYaml.md
            getRedirectedURL.md
            glob.md
            hexDecode.md
            hexEncode.md
            include.md
            includeTemplate.md
            index.md
            ioreg.md
            isExecutable.md
            joinPath.md
            jq.md
            lookPath.md
            lstat.md
            mozillaInstallHash.md
            output.md
            outputList.md
            pruneEmptyDicts.md
            quoteList.md
            replaceAllRegex.md
            setValueAtPath.md
            stat.md
            toIni.md
            toPrettyJson.md
            toString.md
            toStrings.md
            toToml.md
            toYaml.md
            warnf.md
          github-functions/
            gitHubKeys.md
            gitHubLatestRelease.md
            gitHubLatestReleaseAssetURL.md
            gitHubLatestTag.md
            gitHubRelease.md
            gitHubReleaseAssetURL.md
            gitHubReleases.md
            gitHubTags.md
            index.md
          gopass-functions/
            gopass.md
            gopassRaw.md
            index.md
          init-functions/
            exit.md
            index.md
            promptBool.md
            promptBoolOnce.md
            promptChoice.md
            promptChoiceOnce.md
            promptInt.md
            promptIntOnce.md
            promptMultichoice.md
            promptMultichoiceOnce.md
            promptString.md
            promptStringOnce.md
            stdinIsATTY.md
            writeToStdout.md
          keepassxc-functions/
            index.md
            keepassxc.md
            keepassxcAttachment.md
            keepassxcAttribute.md
          keeper-functions/
            index.md
            keeper.md
            keeperDataFields.md
            keeperFindPassword.md
          keyring-functions/
            keyring.md
          lastpass-functions/
            index.md
            lastpass.md
            lastpassRaw.md
          pass-functions/
            index.md
            pass.md
            passFields.md
            passRaw.md
          passhole-functions/
            index.md
            passhole.md
          protonpass-functions/
            index.md
            protonPass.md
            protonPassJSON.md
          secret-functions/
            index.md
            secret.md
            secretJSON.md
          vault-functions/
            vault.md
          directives.md
          index.md
          variables.md
        application-order.md
        concepts.md
        index.md
        plugins.md
        source-state-attributes.md
        target-types.md
README.md
```

# Files

## File: assets/chezmoi.io/docs/reference/command-line-flags/common.md
````markdown
# Common command line flags

The following flags apply to multiple commands where they are relevant.

## Flags

### `--age-recipient` *recipient*

Temporarily override the age recipient for this command. This
only has an effect if age encryption is configured and the `--encrypt` flag is
passed, and cannot be combined with `--age-recipient-file`.

### `--age-recipient-file` *recipient-file*

Temporarily override the age recipient for this command. This
only has an effect if age encryption is configured and the `--encrypt` flag is
passed, and cannot be combined with `--age-recipient`.

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-f`, `--format` `json`|`yaml`

--8<-- "common-flags/format.md"

### `-h`, `--help`

Print help.

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

### `--override-data` *json-data*

--8<-- "common-flags/override-data.md"

### `--override-data-file` *filename*

--8<-- "common-flags/override-data-file.md"

### `-P`, `--parent-dirs`

--8<-- "common-flags/parent-dirs.md"

### `-p`, `--path-style` *style*

--8<-- "common-flags/path-style.md:all"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-false"

### `--tree`

--8<-- "common-flags/tree.md"

## Available entry types

You can provide a list of entry types, separated by commas.
Types can be preceded with `no` to remove them, e.g. `scripts,noalways`.

| Type        | Description                 |
| ----------- | --------------------------- |
| `all`       | All entries                 |
| `none`      | No entries                  |
| `dirs`      | Directories                 |
| `files`     | Files                       |
| `remove`    | Removes                     |
| `scripts`   | Scripts                     |
| `symlinks`  | Symbolic links              |
| `always`    | Scripts that are always run |
| `encrypted` | Encrypted entries           |
| `externals` | External entries            |
| `templates` | Templates                   |
````

## File: assets/chezmoi.io/docs/reference/command-line-flags/developer.md
````markdown
# Developer command line flags

The following flags are global but only relevant for developers and debugging.

## Flags

### `--debug`

Log information helpful for debugging.

[profile]: https://blog.golang.org/pprof
````

## File: assets/chezmoi.io/docs/reference/command-line-flags/global.md
````markdown
# Global command line flags

The following flags are available for all chezmoi commands. Note that some flags
may not have any effect on certain commands.

## Flags

### `--cache` *directory*

> Configuration: `cacheDir`

Use *directory* as the cache directory.

### `--color` *value*

> Configuration: `color`

Colorize diffs, *value* can be `on`, `off`, `auto`, or any boolean-like value
recognized by `promptBool`. The default is `auto` which will colorize diffs only
if the environment variable `$NO_COLOR` is not set and stdout is a terminal.

### `-c`, `--config` *filename*

Read the [configuration][configuration] from *filename*.

### `--config-format` *format*

Assume the configuration file is in the given format. This is only needed if the
config filename does not have an extension, for example when it is `/dev/stdin`.
Supported formats: `json`, `jsonc`, `toml`, `yaml`.

### `-D`, `--destination` *directory*

> Configuration: `destDir`

Use *directory* as the destination directory.

### `-n`, `--dry-run`

Set dry run mode. In dry run mode, the destination directory is never modified.
This is most useful in combination with the `-v` (verbose) flag to print changes
that would be made without making them.

### `--force`

Make changes without prompting.

### `--interactive`

Prompt before applying each target.

### `--less-interactive`

Prompt before applying changed or pre-existing targets.

### `-k`, `--keep-going`

Keep going as far as possible after a encountering an error.

### `--mode` `file`|`symlink`

Mode of operation. The default is `file`.

### `--no-pager`

Do not use the pager.

### `--no-tty`

Do not attempt to get a TTY for prompts. Instead, read them from stdin.

### `-o`, `--output` *filename*

Write the output to *filename* instead of stdout.

### `--persistent-state` *filename*

> Configuration: `persistentState`

Read and write the persistent state from *filename*. By default, chezmoi stores
its persistent state in `chezmoistate.boltdb` in the same directory as its
configuration file.

### `--progress` *value*

Show progress when downloading externals. *value* can be `on`, `off`, or `auto`.
The default is `auto` which shows progress bars when stdout is a terminal.

### `-R`, `--refresh-externals` [*value*]

Control the refresh of the externals cache. *value* can be any of `always`,
`auto`, or `never` and defaults to `always` if no *value* is specified. If no
`--refresh-externals` flag is specified then chezmoi defaults to `auto`.

`always` (or any truthy value as accepted by `parseBool`) causes chezmoi to
re-download externals.

`auto` means only re-download externals that have not been downloaded within
their refresh periods.

`never` (or any other falsy value accepted by `parseBool`) means only download
if no cached external is available.

### `-S`, `--source` *directory*

> Configuration: `sourceDir`

Use *directory* as the source directory.

### `--source-path`

Interpret *targets* passed to the command as paths in the source directory
rather than the destination directory.

### `--use-builtin-age` [*bool*]

> Configuration: `useBuiltinAge`

Use chezmoi's builtin [age encryption][age] instead of an external `age`
command. *value* can be `on`, `off`, `auto`, or any boolean-like value
recognized by `promptBool`. The default is `auto` which will only use the
builtin age if `age.command` cannot be found in `$PATH`.

The builtin `age` command does not support passphrases, symmetric encryption,
or the use of SSH keys.

### `--use-builtin-diff` [*bool*]

Use chezmoi's builtin diff, even if the `diff.command` configuration variable
is set.

### `--use-builtin-git` [*bool*]

> Configuration: `useBuiltinGit`

Use chezmoi's builtin git instead of `git.command` for the `init` and `update`
commands. *value* can be `on`, `off`, `auto`, or any boolean-like value
recognized by `promptBool`. The default is `auto` which will only use the
builtin git if `git.command` cannot be found in `$PATH`.

!!! info

    chezmoi's builtin git has only supports the HTTP and HTTPS transports and
    does not support `git-repo` externals.

### `-v`, `--verbose`

Set verbose mode. In verbose mode, chezmoi prints the changes that it is making
as approximate shell commands, and any differences in files between the target
state and the destination set are printed as unified diffs.

### `--version`

Print the version of chezmoi, the commit at which it was built, and the build
timestamp.

### `-w`, `--working-tree` *directory*

Use *directory* as the git working tree directory. By default, chezmoi searches
the source directory and then its ancestors for the first directory that
contains a `.git` directory.

[configuration]: /reference/configuration-file/index.md
[age]: https://age-encryption.org
````

## File: assets/chezmoi.io/docs/reference/command-line-flags/index.md
````markdown
# Command line flags

Command line flags override any values set in the configuration file.
````

## File: assets/chezmoi.io/docs/reference/commands/add.md
````markdown
# `add` *target*...

Add *target*s to the source state. If any target is already in the source
state, then its source state is replaced with its current state in the
destination directory.

## Flags

### `-a`, `--autotemplate`

Automatically generate a template by replacing strings that match variable
values from the `data` section of the config file with their respective config
names as a template string. Longer substitutions occur before shorter ones.
This implies the `--template` option.

!!! warning

    `--autotemplate` uses a greedy algorithm which occasionally generates
    templates with unwanted variable substitutions. Carefully review any
    templates it generates.

### `--create`

Add files that should exist, irrespective of their contents.

Sets the `create_` source state attribute on the added file.

A file will be created with the given contents if the file does not exist.
If the file already exists, then its contents will not be changed.
This allows for managing files with an initial state but should not be changed
by chezmoi afterwards.

### `--encrypt`

> Configuration: `add.encrypt`

Encrypt files using the defined encryption method.

### `--exact`

Set the `exact` attribute on added directories.

!!! warning

    Directories with the `exact` attributes are statefully synced between target and source directories.
    When running `re-add`, any files deleted from the `exact` target directory will be removed from the source directory.
    Likewise, any files added to the `exact` target directory, will be added to the source directory

### `--follow`

If the last part of a target is a symlink, add the target of the symlink
instead of the symlink itself.

### `--new`

Create a new file if the target does not exist.

### `-p`, `--prompt`

Interactively prompt before adding each file.

### `-q`, `--quiet`

Suppress warnings about adding ignored entries.

### `--secrets` `ignore`|`warning`|`error`

> Configuration: `add.secrets`

Action to take when a secret is found when adding a file. The default is
`warning`.

### `-T`, `--template`

Set the `template` attribute on added files and symlinks.

### `--template-symlinks`

> Configuration: `add.templateSymlinks`

When adding symlink to an absolute path in the source directory or destination
directory, create a symlink template with `.chezmoi.sourceDir` or
`.chezmoi.homeDir`. This is useful for creating portable absolute symlinks.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-f`, `--force`

Add *target*s, even if doing so would cause a source template to be
overwritten.

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

## Examples

```sh
chezmoi add ~/.bashrc
chezmoi add ~/.gitconfig --template
chezmoi add ~/.ssh/id_rsa --encrypt
chezmoi add ~/.vim --recursive
chezmoi add ~/.oh-my-zsh --exact --recursive
```

## Notes

!!! bug

    `chezmoi add` will fail if the entry being added is in a directory
    implicitly created by an [external][external]. See [issue #1574][issue-1574]
    for details.

!!! warning

    `chezmoi add --exact --recursive DIR` works in predictable but surprising
    ways and its use is not recommended for nested directories without taking
    precautions.

    If you have not previously added any files from `~/.config` to chezmoi and
    run `chezmoi add --exact --recursive ~/.config/nvim`, chezmoi will consider
    all files under `~/.config` to be managed, and any file *not* in
    `~/.config/nvim` will be removed on your next `chezmoi apply`. This is
    because `~/.config/nvim` is added as:

    ```text
    exact_dot_config/
        exact_nvim/
          exact_lua/
            …
          …
    ```

    To prevent this, add a `.keep` file *first* before adding the subdirectory
    recursively.

    ```sh
    touch ~/.config/.keep
    chezmoi add ~/.config/.keep
    chezmoi add --recursive --exact ~/.config/nvim
    ```

    See [issue #4223][issue-4223] for details.

[external]: /reference/special-files/chezmoiexternal-format.md
[issue-1574]: https://github.com/twpayne/chezmoi/issues/1574
[issue-4223]: https://github.com/twpayne/chezmoi/issues/4223
````

## File: assets/chezmoi.io/docs/reference/commands/age-keygen.md
````markdown
# `age-keygen` [*identity-file*]

Generate an age identity or convert an age identity to an age recipient.

## Flags

### `--pq`

Generate a post-quantum key pair.

### `-y`, `--convert`

Read an identity file *identity-file* or the standard input and print its
recipient instead of generating an age identity.

## Examples

```sh
chezmoi age-keygen
chezmoi age-keygen -o identity.txt
chezmoi age-keygen -y identity.txt
```
````

## File: assets/chezmoi.io/docs/reference/commands/age.md
````markdown
# `age`

<!-- markdownlint-disable no-duplicate-heading -->

Interact with age's passphrase-based encryption.

## Subcommands

### `age encrypt` [*file*...]

Encrypt file or standard input.

#### `-p`, `--passphrase`

Decrypt with a passphrase.

### `age decrypt` [*file*...]

Decrypt file or standard input.

#### `-p`, `--passphrase`

Decrypt with a passphrase.

## Examples

```sh
chezmoi age encrypt --passphrase plaintext.txt > ciphertext.txt
chezmoi age decrypt --passphrase ciphertext.txt > decrypted-ciphertext.txt
```
````

## File: assets/chezmoi.io/docs/reference/commands/apply.md
````markdown
# `apply` [*target*...]

Ensure that *target*... are in the target state, updating them if necessary. If
no targets are specified, the state of all targets are ensured. If a target has
been modified since chezmoi last wrote it then the user will be prompted if
they want to overwrite the file.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

### `-P`, `--parent-dirs`

--8<-- "common-flags/parent-dirs.md"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

### `--source-path`

Specify targets by source path, rather than target path. This is useful for
applying changes after editing.

## Examples

```sh
chezmoi apply
chezmoi apply --dry-run --verbose
chezmoi apply ~/.bashrc
```
````

## File: assets/chezmoi.io/docs/reference/commands/archive.md
````markdown
# `archive` [*target*....]

Generate an archive of the target state, or only the targets specified. This
can be piped into `tar` to inspect the target state.

## Flags

### `-f`, `--format` *format*

Write the archive in *format*. If `--output` is set the format is guessed from
the extension, otherwise the default is `tar`.

| Supported formats |
| ----------------- |
| `tar`             |
| `tar.gz`          |
| `tgz`             |
| `zip`             |

### `-z`, `--gzip`

Compress the archive with gzip. This is automatically set if the format is
`tar.gz` or `tgz` and is ignored if the format is `zip`.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

### `-P`, `--parent-dirs`

--8<-- "common-flags/parent-dirs.md"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

## Examples

```sh
chezmoi archive | tar tvf -
chezmoi archive --output=dotfiles.tar.gz
chezmoi archive --output=dotfiles.zip
```
````

## File: assets/chezmoi.io/docs/reference/commands/cat-config.md
````markdown
# `cat-config`

Print the configuration file.

## Examples

```sh
chezmoi cat-config
```
````

## File: assets/chezmoi.io/docs/reference/commands/cat.md
````markdown
# `cat` *target*...

Write the target contents of *target*s to stdout. *target*s must be files,
scripts, or symlinks. For files, the target file contents are written. For
scripts, the script's contents are written. For symlinks, the target is
written.

## Examples

```sh
chezmoi cat ~/.bashrc
```
````

## File: assets/chezmoi.io/docs/reference/commands/cd.md
````markdown
# `cd` [*path*]

Launch a shell in the working tree (typically the source directory). chezmoi
will launch the command set by the `cd.command` configuration variable with any
extra arguments specified by `cd.args`. If this is not set, chezmoi will
attempt to detect your shell and finally fall back to an OS-specific default.

If the optional argument *path* is present, the shell will be launched in the
source directory corresponding to *path*.

The shell will have various `CHEZMOI*` environment variables set, as for
scripts.

!!! hint

    This does not change the current directory of the current shell. To do
    that, instead use:

    ```console
    $ cd $(chezmoi source-path)
    ```

## Examples

```sh
chezmoi cd
chezmoi cd ~
chezmoi cd ~/.config
```
````

## File: assets/chezmoi.io/docs/reference/commands/chattr.md
````markdown
# `chattr` *modifier* *target*...

Change the attributes and/or type of *target*s. *modifier* specifies what to
modify.

See [attributes][attributes] for a description of each attribute.

Add attributes by specifying them or their abbreviations directly, optionally
prefixed with a plus sign (`+`). Remove attributes by prefixing them or their
attributes with the string `no` or a minus sign (`-`). The available attribute
modifiers and their abbreviations are:

| Attribute modifier | Abbreviation |
| ------------------ | ------------ |
| `after`            | `a`          |
| `before`           | `b`          |
| `empty`            | `e`          |
| `encrypted`        | *none*       |
| `exact`            | *none*       |
| `executable`       | `x`          |
| `external`         | *none*       |
| `once`             | `o`          |
| `onchange`         | *none*       |
| `private`          | `p`          |
| `readonly`         | `r`          |
| `remove`           | *none*       |
| `template`         | `t`          |

The type of a target can be changed using a type modifier:

| Type modifier |
| ------------- |
| `create`      |
| `modify`      |
| `script`      |
| `symlink`     |

The negative form of type modifiers, e.g. `nocreate`, changes the target to be
a regular file if it is of that type, otherwise the type is left unchanged.

Multiple modifications may be specified by separating them with a comma (`,`).
If you use the `-`*modifier* form then you must put *modifier* after a `--` to
prevent chezmoi from interpreting `-`*modifier* as an option.

## Common flags

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-false"

## Examples

```sh
chezmoi chattr template ~/.bashrc
chezmoi chattr noempty ~/.profile
chezmoi chattr private,template ~/.netrc
chezmoi chattr -- -x ~/.zshrc
chezmoi chattr +create,+private ~/.kube/config
```

[attributes]: /reference/source-state-attributes.md
````

## File: assets/chezmoi.io/docs/reference/commands/completion.md
````markdown
# `completion` *shell*

Generate shell completion code for the specified shell (`bash`, `fish`,
`powershell`, or `zsh`).

## Examples

```sh
chezmoi completion bash
chezmoi completion fish --output=~/.config/fish/completions/chezmoi.fish
```
````

## File: assets/chezmoi.io/docs/reference/commands/data.md
````markdown
# `data`

Write the computed template data to stdout.

## Common flags

### `-f`, `--format` `json`|`yaml`

--8<-- "common-flags/format.md"

## Examples

```sh
chezmoi data
chezmoi data --format=yaml
```
````

## File: assets/chezmoi.io/docs/reference/commands/decrypt.md
````markdown
# `decrypt` [*file*...]

Decrypt *file*s using chezmoi's configured encryption. If no files are given,
decrypt the standard input. The decrypted result is written to the standard
output or a file if the `--output` flag is set.
````

## File: assets/chezmoi.io/docs/reference/commands/destroy.md
````markdown
# `destroy` *target*...

Remove *target* from the source state, the destination directory, and the state.

!!! danger

    The `destroy` command permanently removes files both from your home
    directory and chezmoi's source directory.

    Only run `chezmoi destroy` if you have a separate backup of your home
    directory and your source directory.

    If you want chezmoi to stop managing the file use [`forget`][forget]
    instead.

    If you want to remove all traces of chezmoi from your system use
    [`purge`][purge] instead.

## Common flags

### `--force`

Destroy without prompting.

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-false"

[forget]: /reference/commands/forget.md
[purge]: /reference/commands/purge.md
````

## File: assets/chezmoi.io/docs/reference/commands/diff.md
````markdown
# `diff` [*target*...]

Print the difference between the target state and the destination state for
*target*s. If no targets are specified, print the differences for all targets.

If a `diff.pager` command is set in the configuration file then the output will
be piped into it.

If `diff.command` is set then it will be invoked to show individual file
differences with `diff.args` passed as arguments. Each element of `diff.args`
is interpreted as a template with the variables `.Destination` and `.Target`
available corresponding to the path of the file in the source and target state
respectively. The default value of `diff.args` is
`["{{ .Destination }}", "{{ .Target }}"]`. If `diff.args` does not contain any
template arguments then `{{ .Destination }}` and `{{ .Target }}` will be
appended automatically.

## Flags

### `--pager` *pager*

> Configuration: `diff.pager`

Pager to use for output.

### `--reverse`

> Configuration: `diff.reverse`

Reverse the direction of the diff, i.e. show the changes to the target required
to match the destination.

### `--script-contents`

Show script contents, defaults to `true`.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

### `-P`, `--parent-dirs`

--8<-- "common-flags/parent-dirs.md"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-false"

## Examples

```sh
chezmoi diff
chezmoi diff ~/.bashrc
```
````

## File: assets/chezmoi.io/docs/reference/commands/docker.md
````markdown
# `docker`

<!-- markdownlint-disable no-duplicate-heading -->

!!! Warning

    `docker` is an experimental command.

!!! Hint

    To use [podman](https://podman.io/) instead of Docker, set the
    `docker.command` configuration variable to `podman`.

Install chezmoi, run `chezmoi init --apply`, and optionally execute your shell
in [Docker](https://docker.com/) containers.

## Subcommands

### `exec` *container-id* *init-args*...

Install chezmoi, run `chezmoi init --apply *init-args*`, and execute your shell
in the existing Docker container *container-id*.

#### Flags

##### `-i`, `--interactive`

Keep stdin open even if not attached.

##### `-p`, `--package-manager` *package-manager*

Install chezmoi using *package-manager*, if possible. Valid values for
*package-manager* include `apk`, `apt-get`, `brew`, `dnf`, `nix-env`, `pacman`,
`port`, `pkg`, `rpm`, `snap`, `xbps-install`, and `zypper`. Otherwise, fall back
to `curl` or `wget` installation. If neither `curl` nor `wget` are installed
then install them with *package-manager*.

##### `-s`, `--shell`

After installing chezmoi, initializing your dotfiles, execute your shell. This
is the default.

### `run` *image-id* *init-args*...

Create a new Docker container using *image-id*, and in it, install chezmoi, run
`chezmoi init --apply *init-args*`, and execute your shell.

#### Flags

##### `-p`, `--package-manager` *package-manager*

Install chezmoi using *package-manager*, if possible. Valid values for
*package-manager* include `apk`, `apt-get`, `brew`, `dnf`, `nix-env`, `pacman`,
`port`, `pkg`, `rpm`, `snap`, `xbps-install`, and `zypper`. Otherwise, fall back
to `curl` or `wget` installation. If neither `curl` nor `wget` are installed
then install them with *package-manager*.

## Examples

```sh
chezmoi docker exec $CONTAINER_ID $GITHUB_USERNAME
chezmoi docker run -p apk alpine:latest $GITHUB_USERNAME
```
````

## File: assets/chezmoi.io/docs/reference/commands/doctor.md
````markdown
# `doctor`

Check for potential problems.

## Flags

### `--no-network`

Do not use any network connections.

## Examples

```sh
chezmoi doctor
```
````

## File: assets/chezmoi.io/docs/reference/commands/dump-config.md
````markdown
# `dump-config`

Dump the configuration.

## Common flags

### `-f`, `--format` `json`|`yaml`

--8<-- "common-flags/format.md"

## Examples

```sh
chezmoi dump-config
```
````

## File: assets/chezmoi.io/docs/reference/commands/dump.md
````markdown
# `dump` [*target*...]

Dump the target state of *target*s. If no targets are specified, then the
entire target state.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-f`, `--format` `json`|`yaml`

--8<-- "common-flags/format.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

### `-P`, `--parent-dirs`

--8<-- "common-flags/parent-dirs.md"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

## Examples

```sh
chezmoi dump ~/.bashrc
chezmoi dump --format=yaml
```
````

## File: assets/chezmoi.io/docs/reference/commands/edit-config-template.md
````markdown
# `edit-config-template`

Edit the configuration file template. If no configuration file template exists,
then a new one is created with the contents of the current config file.

## Examples

```sh
chezmoi edit-config-template
```
````

## File: assets/chezmoi.io/docs/reference/commands/edit-config.md
````markdown
# `edit-config`

Edit the configuration file.

## Examples

```sh
chezmoi edit-config
```
````

## File: assets/chezmoi.io/docs/reference/commands/edit-encrypted.md
````markdown
# `edit-encrypted` *filename*...

Edit the encrypted files *filename*s.

Each *filename* is decrypted to a temporary directory, the editor is invoked on
the decrypted files. After the editor returns, each the decrypted file is
re-encrypted.

## Examples

  ```sh
  chezmoi edit-encrypted encrypted_file
  ```
````

## File: assets/chezmoi.io/docs/reference/commands/edit.md
````markdown
# `edit` [*target*...]

Edit the source state of *target*s, which must be files or symlinks. If no
targets are given then the working tree of the source directory is opened.

Encrypted files are decrypted to a private temporary directory and the editor
is invoked with the decrypted file. When the editor exits the edited decrypted
file is re-encrypted and replaces the original file in the source state.

If the operating system supports hard links, then the edit command invokes the
editor with filenames which match the target filename, unless the
`edit.hardlink` configuration variable is set to `false` or the
`--hardlink=false` command line flag is set. Templates preserve their `.tmpl`
extension so editors can highlight them as templates.

!!! hint

    Depending on your editor, you can set the format of a file in the file itself
    using a [modeline][modelines]. This can be useful if you want to syntax
    highlight a template as a different format.

## Flags

### `-a`, `--apply`

> Configuration: `edit.apply`

Apply target immediately after editing. Ignored if there are no targets.

### `--hardlink` *bool*

> Configuration: `edit.hardlink`

Invoke the editor with a hard link to the source file with a name matching the
target filename. This can help the editor determine the type of the file
correctly. This is the default.

!!! hint

    Creating hardlinks is not possible between different filesystems. Hence,
    if your [`tempDir`][tempdir] resides on a different filesystem (e.g. a
    [tmpfs][tmpfs], which is sometimes used for `/tmp`), this will not work.

### `--watch`

> Configuration: `edit.watch`

Automatically apply changes when files are saved, with the following limitations:

* Only available when `chezmoi edit` is invoked with arguments (i.e.
  argument-free `chezmoi edit` is not supported).
* All edited files are applied when any file is saved.
* Only the edited files are watched, not any dependent files (e.g.
  `.chezmoitemplates` and `include`d files in templates are not watched).
* Only works on operating systems supported by [fsnotify][fsnotify].
* Only works if `edit.hardlink` is enabled and works.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

## Examples

  ```sh
  chezmoi edit ~/.bashrc
  chezmoi edit ~/.bashrc --apply
  chezmoi edit
  ```

[fsnotify]: https://github.com/fsnotify/fsnotify
[modelines]: https://vimhelp.org/options.txt.html#auto-setting
[tempdir]: /reference/configuration-file/variables.md#tempdir
[tmpfs]: https://en.wikipedia.org/wiki/Tmpfs
````

## File: assets/chezmoi.io/docs/reference/commands/encrypt.md
````markdown
# `encrypt` [*file*...]

Encrypt *file*s using chezmoi's configured encryption. If no files are given,
encrypt the standard input. The encrypted result is written to the standard
output or a file if the `--output` flag is set.
````

## File: assets/chezmoi.io/docs/reference/commands/execute-template.md
````markdown
# `execute-template` [*template*...]

Execute *template*s. This is useful for [testing templates][testing] or for
calling chezmoi from other scripts. *templates* are interpreted as literal
templates, with no whitespace added to the output between arguments. If no
templates are specified, the template is read from stdin.

## Flags

### `-f`, `--file`

Treat the arguments as filenames, not literal templates.

### `-i`, `--init`

Include simulated functions only available during `chezmoi init`.

### `--left-delimiter` *delimiter*

Set the left template delimiter.

### `--promptBool` *pairs*

Simulate the `promptBool` template function with a function that returns values
from *pairs*. *pairs* is a comma-separated list of *prompt*`=`*value* pairs. If
`promptBool` is called with a *prompt* that does not match any of *pairs*, then
it returns false.

### `--promptChoice` *pairs*

Simulate the `promptChoice` template function with a function that returns
values from *pairs*. *pairs* is a comma-separated list of *prompt*`=`*value*
pairs. If `promptChoice` is called with a *prompt* that does not match any of
*pairs*, then it returns *prompt* unchanged.

### `--promptInt` *pairs*

Simulate the `promptInt` template function with a function that returns values
from *pairs*. *pairs* is a comma-separated list of *prompt*`=`*value* pairs. If
`promptInt` is called with a *prompt* that does not match any of *pairs*, then
it returns zero.

### `--promptMultichoice` *pairs*

Simulate the `promptMultichoice` template function with a function that returns
values from *pairs*. *pairs* is a comma-separated list of *prompt*`=`*value*
pairs. If `promptMultichoice` is called with a *prompt* that does not match any
of *pairs*, then it returns *prompt* as an array.

### `-p`, `--promptString` *pairs*

Simulate the `promptString` template function with a function that returns
values from *pairs*. *pairs* is a comma-separated list of *prompt*`=`*value*
pairs. If `promptString` is called with a *prompt* that does not match any of
*pairs*, then it returns *prompt* unchanged.

### `--right-delimiter` *delimiter*

Set the right template delimiter.

### `--stdinisatty` *bool*

Simulate the `stdinIsATTY` function by returning *bool*.

### `--with-stdin`

If run with arguments, then set `.chezmoi.stdin` to the contents of the standard
input.

## Examples

```sh
chezmoi execute-template '{{ .chezmoi.sourceDir }}'
chezmoi execute-template '{{ .chezmoi.os }}' / '{{ .chezmoi.arch }}'
echo '{{ .chezmoi | toJson }}' | chezmoi execute-template
chezmoi execute-template --init --promptString email=me@home.org < ~/.local/share/chezmoi/.chezmoi.toml.tmpl
```

[testing]: /user-guide/templating.md#testing-templates
````

## File: assets/chezmoi.io/docs/reference/commands/forget.md
````markdown
# `forget` *target*...

Remove *target*s from the source state, i.e. stop managing them. *target*s must
have entries in the source state. They cannot be externals.

## Examples

```sh
chezmoi forget ~/.bashrc
```
````

## File: assets/chezmoi.io/docs/reference/commands/generate.md
````markdown
# `generate` *output*

Generates *output* for use with chezmoi. The currently supported *output*s are:

| Output                  | Description                                                                   |
| ----------------------- | ----------------------------------------------------------------------------- |
| `git-commit-message`    | A git commit message, describing the changes to the source directory.         |
| `install.sh`            | An install script, suitable for use with GitHub Codespaces                    |
| `install-init-shell.sh` | A script which installs chezmoi, runs `chezmoi init`, and executes your shell |

## Examples

```sh
chezmoi generate install.sh > install.sh
chezmoi git -- commit -m "$(chezmoi generate git-commit-message)"
chezmoi generate install-init-shell.sh $GITHUB_USERNAME
```
````

## File: assets/chezmoi.io/docs/reference/commands/git.md
````markdown
# `git` [*arg*...]

Run `git` *args* in the working tree (typically the source directory).

!!! note

    Flags in *args* must occur after `--` to prevent chezmoi from interpreting
    them.

## Examples

```sh
chezmoi git add .
chezmoi git add dot_gitconfig
chezmoi git -- commit -m "Add .gitconfig"
```
````

## File: assets/chezmoi.io/docs/reference/commands/help.md
````markdown
# `help` [*command*...]

Print the help associated with *command*, or general help if no command is
given.
````

## File: assets/chezmoi.io/docs/reference/commands/ignored.md
````markdown
# `ignored`

Print the list of entries ignored by chezmoi.

## Common flags

### `-0`, `--nul-path-separator`

--8<-- "common-flags/nul-path-separator.md"

### `-t`, `--tree`

--8<-- "common-flags/tree.md"

## Examples

```sh
chezmoi ignored
```
````

## File: assets/chezmoi.io/docs/reference/commands/import.md
````markdown
# `import` *filename*

Import the source state from an archive file in to a directory in the source
state. This is primarily used to make subdirectories of your home directory
exactly match the contents of a downloaded archive. You will generally always
want to set the `--destination`, `--exact`, and `--remove-destination` flags.

The supported archive formats are `rar`, `tar`, `tar.gz`, `tgz`, `tar.bz2`,
`tbz2`, `txz`, `tar.zst`, and `zip`.

## Flags

### `-d`, `--destination` *directory*

Set the destination (in the source state) where the archive will be imported.

### `--exact`

Set the `exact` attribute on all imported directories.

### `-r`, `--remove-destination`

Remove destination (in the source state) before importing.

### `--strip-components` *n*

Strip *n* leading components from paths.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

## Examples

```sh
curl -s -L -o ${TMPDIR}/oh-my-zsh-master.tar.gz https://github.com/ohmyzsh/ohmyzsh/archive/master.tar.gz
mkdir -p $(chezmoi source-path)/dot_oh-my-zsh
chezmoi import --strip-components 1 --destination ~/.oh-my-zsh ${TMPDIR}/oh-my-zsh-master.tar.gz
```
````

## File: assets/chezmoi.io/docs/reference/commands/index.md
````markdown
# Commands

This section provides documentation for chezmoi commands and their arguments.

All commands accept [global flags][global], though some flags may have no effect
on certain commands. Many commands also share [common flags][common].

[global]: /reference/command-line-flags/global.md
[common]: /reference/command-line-flags/common.md
````

## File: assets/chezmoi.io/docs/reference/commands/init.md
````markdown
# `init` [*repo*]

Setup the source directory, generate the config file, and optionally update the
destination directory to match the target state. This is done in the following
order:

1. The source directory is initialized. If chezmoi does not detect a Git
   repository in the source directory, chezmoi will clone the provided *repo*
   into the source directory. If no *repo* is provided, chezmoi will initialize
   a new Git repository.

2. If the initialized source directory contains a `.chezmoi.$FORMAT.tmpl` file,
   a new configuration file will be created using that file as a template.

3. If the `--apply` flag is provided, `chezmoi apply` is run.

4. If the `--purge` flag is provided, chezmoi will remove the source, config,
   and cache directories.

5. If the `--purge-binary` is passed, chezmoi will attempt to remove its own
   binary.

By default, if *repo* is given, chezmoi will guess the full git repo URL, using
HTTPS by default, or SSH if the `--ssh` option is specified, according to the
following patterns:

| Pattern            | HTTPS Repo                                  | SSH repo                           |
| ------------------ | ------------------------------------------- | ---------------------------------- |
| `user`             | `https://user@github.com/user/dotfiles.git` | `git@github.com:user/dotfiles.git` |
| `user/repo`        | `https://user@github.com/user/repo.git`     | `git@github.com:user/repo.git`     |
| `site/user/repo`   | `https://user@site/user/repo.git`           | `git@site:user/repo.git`           |
| `sr.ht/~user`      | `https://user@git.sr.ht/~user/dotfiles`     | `git@git.sr.ht:~user/dotfiles.git` |
| `sr.ht/~user/repo` | `https://user@git.sr.ht/~user/repo`         | `git@git.sr.ht:~user/repo.git`     |

To disable git repo URL guessing, pass the `--guess-repo-url=false` option.

!!! info

    If you are using a different version control system, there are different
    steps [required for repo initialization][alt-vcs]. To prevent chezmoi from
    trying to clone or create a Git repository, add an empty `.git` directory to
    the source directory.

    ```sh
    mkdir -p ~/.local/share/chezmoi/.git
    ```

--8<-- "config-format.md"

## Flags

### `-a`, `--apply`

Run `chezmoi apply` after checking out the repo and creating the config file.

### `--branch` *branch*

Check out *branch* instead of the default branch.

### `-C`, `--config-path` *path*

Write the generated config file to *path* instead of the default location.

### `--data` *bool*

Include existing template data when creating the config file. This defaults to
`true`. Set this to `false` to simulate creating the config file with no
existing template data.

### `-d`, `--depth` *depth*

Clone the repo with depth *depth*.

### `--git-lfs` *bool*

Run `git lfs pull` after cloning the repo.

### `-g`, `--guess-repo-url` *bool*

Guess the repo URL from the *repo* argument. This defaults to `true`.

### `--one-shot`

`--one-shot` is the equivalent of `--apply`, `--depth=1`, `--force`, `--purge`,
and `--purge-binary`. It attempts to install your dotfiles with chezmoi and then
remove all traces of chezmoi from the system. This is useful for setting up
temporary environments (e.g. Docker containers).

### `--prompt`

Force the `prompt*Once` template functions to prompt.

### `--promptBool` *pairs*

Populate the `promptBool` template function with values from *pairs*. *pairs* is
a comma-separated list of *prompt*`=`*value* pairs. If `promptBool` is called
with a *prompt* that does not match any of *pairs*, then it prompts the user for
a value.

### `--promptChoice` *pairs*

Populate the `promptChoice` template function with values from *pairs*. *pairs*
is a comma-separated list of *prompt*`=`*value* pairs. If `promptChoice` is
called with a *prompt* that does not match any of *pairs*, then it prompts the
user for a value.

### `--promptDefaults`

Make all `prompt*` template function calls with a default value return that
default value instead of prompting.

### `--promptInt` *pairs*

Populate the `promptInt` template function with values from *pairs*. *pairs* is
a comma-separated list of *prompt*`=`*value* pairs. If `promptInt` is called
with a *prompt* that does not match any of *pairs*, then it prompts the user for
a value.

### `--promptMultichoice` *pairs*

Populate the `promptMultichoice` template function with values from *pairs*.
*pairs* is a comma-separated list of *prompt*`=`*value*[`/`*value*] pairs. If
`promptMultichoice` is called with a *prompt* that does not match any of
*pairs*, then it prompts the user for values.

### `--promptString` *pairs*

Populate the `promptString` template function with values from *pairs*. *pairs*
is a comma-separated list of *prompt*`=`*value* pairs. If `promptString` is
called with a *prompt* that does not match any of *pairs*, then it prompts the
user for a value.

### `-p`, `--purge`

Remove the source and config directories after applying.

### `-P`, `--purge-binary`

Attempt to remove the chezmoi binary after applying.

### `--recurse-submodules` *bool*

Recursively clone submodules. This defaults to `true`.

### `--ssh`

Guess an SSH repo URL instead of an HTTPS repo.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

## Examples

```sh
chezmoi init user
chezmoi init user --apply
chezmoi init user --apply --purge
chezmoi init user/dots
chezmoi init codeberg.org/user
chezmoi init gitlab.com/user
```

[alt-vcs]: /user-guide/advanced/customize-your-source-directory.md#use-a-different-version-control-system-to-git
````

## File: assets/chezmoi.io/docs/reference/commands/license.md
````markdown
# `license`

Print chezmoi's license.

## Examples

```sh
chezmoi license
```
````

## File: assets/chezmoi.io/docs/reference/commands/list.md
````markdown
# `list`

`list` is an alias for `managed`.
````

## File: assets/chezmoi.io/docs/reference/commands/manage.md
````markdown
# `manage` *target*...

`manage` is an alias for `add` for symmetry with `unmanage`.
````

## File: assets/chezmoi.io/docs/reference/commands/managed.md
````markdown
# `managed` [*path*...]

List all managed entries in the destination directory under all *path*s in
alphabetical order. When no *path*s are supplied, list all managed entries in
the destination directory in alphabetical order.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-f`, `--format` `json`|`yaml`

--8<-- "common-flags/format.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `-0`, `--nul-path-separator`

--8<-- "common-flags/nul-path-separator.md"

### `-p`, `--path-style` *style*

--8<-- "common-flags/path-style.md:all"

### `-t`, `--tree`

--8<-- "common-flags/tree.md"

## Examples

```sh
chezmoi managed
chezmoi managed --include=files
chezmoi managed --include=files,symlinks
chezmoi managed -i dirs
chezmoi managed -i dirs,files
chezmoi managed -i files ~/.config
chezmoi managed --exclude=encrypted --path-style=source-relative
```
````

## File: assets/chezmoi.io/docs/reference/commands/merge-all.md
````markdown
# `merge-all`

Perform a three-way merge for file whose actual state does not match its target
state. The merge is performed with `chezmoi merge`.

## Common flags

### `--init`

--8<-- "common-flags/init.md"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

## Examples

```sh
chezmoi merge-all
```
````

## File: assets/chezmoi.io/docs/reference/commands/merge.md
````markdown
# `merge` *target*...

Perform a three-way merge between the destination state, the target state, and
the source state for each *target*. The merge tool is defined by the
`merge.command` configuration variable, and defaults to `vimdiff`. If multiple
targets are specified the merge tool is invoked separately and sequentially for
each target. If the target state cannot be computed (for example if source is a
template containing errors or an encrypted file that cannot be decrypted) a
two-way merge is performed instead.

The order of arguments to `merge.command` is set by `merge.args`. Each argument
is interpreted as a template with the variables `.Destination`, `.Source`, and
`.Target` available corresponding to the path of the file in the destination
state, the source state, and the target state respectively. The default value
of `merge.args` is `["{{ .Destination }}", "{{ .Source }}", "{{ .Target }}"]`.
If `merge.args` does not contain any template arguments then `{{ .Destination
}}`, `{{ .Source }}`, and `{{ .Target }}` will be appended automatically.

## Examples

```sh
chezmoi merge ~/.bashrc
```
````

## File: assets/chezmoi.io/docs/reference/commands/purge.md
````markdown
# `purge`

Remove chezmoi's configuration, state, and source directory, but leave the
target state intact.

## Flags

### `-P`, `--binary`

Purge chezmoi binary.

## Common flags

### `--force`

Remove without prompting.

## Examples

```sh
chezmoi purge
chezmoi purge --force
```
````

## File: assets/chezmoi.io/docs/reference/commands/re-add.md
````markdown
# `re-add` [*target*...]

Re-add modified files in the target state, preserving any `encrypted_`
attributes. chezmoi will not overwrite templates, and all entries that are not
files are ignored. Directories are recursed into by default.

If no *target*s are specified then all modified files are re-added. If one or
more *target*s are given then only those targets are re-added.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--re-encrypt`

Re-encrypt encrypted files.

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

## Examples

```sh
chezmoi re-add
chezmoi re-add ~/.bashrc
chezmoi re-add --recursive=false ~/.config/git
```

## Notes

!!! hint

    If you want to re-add a single file unconditionally, use `chezmoi add --force` instead.
````

## File: assets/chezmoi.io/docs/reference/commands/remove.md
````markdown
# `remove`

The `remove` command has been removed. Use the [`forget` command][forget] or
the [`destroy` command][destroy] instead.

[forget]: /reference/commands/forget.md
[destroy]: /reference/commands/destroy.md
````

## File: assets/chezmoi.io/docs/reference/commands/rm.md
````markdown
# `rm`

The `rm` command has been removed. Use the [`forget` command][forget] or the
[`destroy` command][destroy] instead.

[forget]: /reference/commands/forget.md
[destroy]: /reference/commands/destroy.md
````

## File: assets/chezmoi.io/docs/reference/commands/secret.md
````markdown
# `secret`

<!-- markdownlint-disable no-duplicate-heading -->

Run a secret manager's CLI, passing any extra arguments to the secret manager's
CLI. This is primarily for verifying chezmoi's integration with a custom secret
manager. Normally you would use chezmoi's existing template functions to retrieve secrets.

!!! note

    If you need to pass flags to the secret manager's CLI you must separate
    them with `--` to prevent chezmoi from interpreting them.

## Subcommands

### `secret keyring delete`

#### `--service` *string*

Name of the service.

#### `--user` *string*

Name of the user.

### `secret keyring get`

#### `--service` *string*

Name of the service.

#### `--user` *string*

Name of the user.

### `secret keyring set`

#### `--service` *string*

Name of the service.

#### `--user` *string*

Name of the user.

#### `--value` *string*

New value.

## Examples

```sh
chezmoi secret keyring set --service=service --user=user --value=password
chezmoi secret keyring get --service=service --user=user
chezmoi secret keyring delete --service=service --user=user
```

## Notes

!!! warning

    On FreeBSD, the `secret keyring` command is only available if chezmoi was
    compiled with cgo enabled. The official release binaries of chezmoi are
    **not** compiled with cgo enabled, and `secret keyring` command is not
    available.
````

## File: assets/chezmoi.io/docs/reference/commands/source-path.md
````markdown
# `source-path` [*target*...]

Print the path to each target's source state. If no targets are specified then
print the source directory.

## Examples

```sh
chezmoi source-path
chezmoi source-path ~/.bashrc
```
````

## File: assets/chezmoi.io/docs/reference/commands/ssh.md
````markdown
# `ssh` *host* *init-args*...

SSH to *host*, install chezmoi, run `chezmoi init --apply *init-args*`, and
executes your shell.

!!! Warning

    `ssh` is an experimental, potentially destructive, command.

## Flags

### `-p`, `--package-manager` *package-manager*

Install chezmoi using *package-manager*, if possible. Valid values for
*package-manager* include `apk`, `apt-get`, `brew`, `dnf`, `nix-env`, `pacman`,
`port`, `pkg`, `rpm`, `snap`, `xbps-install`, and `zypper`. Otherwise, fall back
to `curl` or `wget` installation. If neither `curl` nor `wget` are installed
then install them with *package-manager*.

### `-s`, `--shell`

After installing chezmoi, initializing your dotfiles, execute your shell. This
is the default.

## Examples

```sh
chezmoi ssh $HOSTNAME $GITHUB_USERNAME
chezmoi ssh $HOSTNAME -- --one-shot $GITHUB_USERNAME
```
````

## File: assets/chezmoi.io/docs/reference/commands/state.md
````markdown
# `state`

Manipulate the persistent state.

!!! hint

    To get a full list of subcommands run:

    ```console
    $ chezmoi state help
    ```

## Subcommands

### `data`

Print the raw data in the persistent state.

### `delete`

Delete a value from the persistent state.

### `delete-bucket`

Delete a bucket from the persistent state.

### `dump`

Generate a dump of the persistent state.

### `get`

Get a value from the persistent state.

### `get-bucket`

Get a bucket from the persistent state.

### `reset`

Reset the persistent state.

### `set`

Set a value from the persistent state

## Examples

```sh
chezmoi state data
chezmoi state delete --bucket=$BUCKET --key=$KEY
chezmoi state delete-bucket --bucket=$BUCKET
chezmoi state dump
chezmoi state get --bucket=$BUCKET --key=$KEY
chezmoi state get-bucket --bucket=$BUCKET
chezmoi state set --bucket=$BUCKET --key=$KEY --value=$VALUE
chezmoi state reset
```
````

## File: assets/chezmoi.io/docs/reference/commands/status.md
````markdown
# `status`

Print the status of the files and scripts managed by chezmoi in a format
similar to [`git status`][git-status].

The first column of output indicates the difference between the last state
written by chezmoi and the actual state. The second column indicates the
difference between the actual state and the target state, and what effect
running [`chezmoi apply`][apply] will have.

| Character | Meaning   | First column       | Second column          |
| --------- | --------- | ------------------ | ---------------------- |
| Space     | No change | No change          | No change              |
| `A`       | Added     | Entry was created  | Entry will be created  |
| `D`       | Deleted   | Entry was deleted  | Entry will be deleted  |
| `M`       | Modified  | Entry was modified | Entry will be modified |
| `R`       | Run       | Not applicable     | Script will be run     |

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

### `-P`, `--parent-dirs`

--8<-- "common-flags/parent-dirs.md"

### `-p`, `--path-style` *style*

--8<-- "common-flags/path-style.md:all"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

## Examples

```sh
chezmoi status
```

[git-status]: https://git-scm.com/docs/git-status
[apply]: /reference/commands/apply.md
````

## File: assets/chezmoi.io/docs/reference/commands/target-path.md
````markdown
# `target-path` [*source-path*...]

Print the target path of each source path. If no source paths are specified then
print the target directory.

## Examples

```sh
chezmoi target-path
chezmoi target-path ~/.local/share/chezmoi/dot_zshrc
```
````

## File: assets/chezmoi.io/docs/reference/commands/unmanage.md
````markdown
# `unmanage` *target*...

`unmanage` is an alias for `forget` for symmetry with `manage`.
````

## File: assets/chezmoi.io/docs/reference/commands/unmanaged.md
````markdown
# `unmanaged` [*path*...]

List all unmanaged files in *path*s. When no *path*s are supplied, list all
unmanaged files in the destination directory.

It is an error to supply *path*s that are not found on the file system.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `-0`, `--nul-path-separator`

--8<-- "common-flags/nul-path-separator.md"

### `-p`, `--path-style` *style*

--8<-- "common-flags/path-style.md:no-source-tree"

### `-t`, `--tree`

--8<-- "common-flags/tree.md"

## Examples

```sh
chezmoi unmanaged
chezmoi unmanaged ~/.config/chezmoi ~/.ssh
```
````

## File: assets/chezmoi.io/docs/reference/commands/update.md
````markdown
# `update`

Pull changes from the source repo and apply any changes.

If `update.command` is set then chezmoi will run `update.command` with
`update.args` in the working tree. Otherwise, chezmoi will run `git pull
--autostash --rebase [--recurse-submodules]` , using chezmoi's builtin git if
`useBuiltinGit` is `true` or if `git.command` cannot be found in `$PATH`.

## Flags

### `-a`, `--apply`

Apply changes after pulling, `true` by default. Can be disabled with `--apply=false`.

### `--recurse-submodules`

Update submodules recursively. This defaults to `true`. Can be disabled with `--recurse-submodules=false`.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

### `-P`, `--parent-dirs`

--8<-- "common-flags/parent-dirs.md"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

## Examples

```sh
chezmoi update
```
````

## File: assets/chezmoi.io/docs/reference/commands/upgrade.md
````markdown
# `upgrade`

Upgrade chezmoi by downloading and installing the latest released version. This
will call the GitHub API to determine if there is a new version of chezmoi
available, and if so, download and attempt to install it in the same way as
chezmoi was previously installed.

If the any of the `$CHEZMOI_GITHUB_ACCESS_TOKEN`, `$CHEZMOI_GITHUB_TOKEN`,
`$GITHUB_ACCESS_TOKEN`, or `$GITHUB_TOKEN` environment variables are set, then
the first value found will be used to authenticate requests to the GitHub API,
otherwise unauthenticated requests are used which are subject to stricter [rate
limiting][rate]. Unauthenticated requests should be sufficient for most cases.

!!! warning

    If you installed chezmoi using a package manager, the `upgrade` command
    might have been removed by the package maintainer.

## Flags

### `--executable` *filename*

Set name of executable to replace.

### `--method` *method*

Override the upgrade method that was automatically detected by chezmoi.

!!! danger

    This flag should only be used when recommended by chezmoi developers.

| Methods                | Description                                                                        |
| ---------------------- | ---------------------------------------------------------------------------------- |
| `brew-upgrade`         | Run `brew upgrade chezmoi`.                                                        |
| `replace-executable`   | Download the latest released executable from Github.                               |
| `snap-refresh`         | Run `snap refresh chezmoi`.                                                        |
| `sudo-upgrade-package` | Same as `upgrade-package` but use `sudo`.                                          |
| `upgrade-package`      | Download and install `.apk`, `.deb` or `.rpm` package. Run `pacman` on Arch Linux. |

[rate]: https://developer.github.com/v3/#rate-limiting
````

## File: assets/chezmoi.io/docs/reference/commands/verify.md
````markdown
# `verify` [*target*...]

Verify that all *target*s match their target state. chezmoi exits with code 0
(success) if all targets match their target state, or 1 (failure) otherwise. If
no targets are specified then all targets are checked.

## Common flags

### `-x`, `--exclude` *types*

--8<-- "common-flags/exclude.md"

### `-i`, `--include` *types*

--8<-- "common-flags/include.md"

### `--init`

--8<-- "common-flags/init.md"

### `-P`, `--parent-dirs`

--8<-- "common-flags/parent-dirs.md"

### `-r`, `--recursive`

--8<-- "common-flags/recursive.md:default-true"

## Examples

```sh
chezmoi verify
chezmoi verify ~/.bashrc
```
````

## File: assets/chezmoi.io/docs/reference/configuration-file/editor.md
````markdown
# Editor

The editor used is the first non-empty string of the `edit.command`
configuration variable, the `$VISUAL` environment variable, the `$EDITOR`
environment variable. If none are set then chezmoi falls back to `notepad.exe`
on Windows systems and `vi` on non-Windows systems.

When the `edit.command` configuration variable is used, extra arguments can be
passed to the editor with the `edit.args` configuration variable.

chezmoi will emit a warning if the editor returns in less than
`edit.minDuration` (default `1s`). To disable this warning, set
`edit.minDuration` to `0`.
````

## File: assets/chezmoi.io/docs/reference/configuration-file/hooks.md
````markdown
# Hooks

Hook commands are executed before and after events. Unlike scripts, hooks are
always run, even if `--dry-run` is specified. Hooks should be fast and
idempotent.

The following events are defined:

| Event                 | Trigger                                       |
| --------------------- | --------------------------------------------- |
| *command*, e.g. `add` | Running `chezmoi command`, e.g. `chezmoi add` |
| `git-auto-commit`     | Generating an automatic git commit            |
| `git-auto-push`       | Running an automatic git push                 |
| `read-source-state`   | Reading the source state                      |

Each event can have a `.pre` and/or a `.post` command. The *event*.`pre` command
is executed before *event* occurs and the *event*`.post` command is executed
after *event* has occurred.

A command contains a `command` or `script` and an optional array of strings
`args`. `command`s are executed directly. `script`s are executed with configured
interpreter for the script's extension, see the [section on
interpreters][interpreters].

!!! example

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    [hooks.read-source-state.pre]
    command = "echo"
    args = ["pre-read-source-state-hook"]

    [hooks.apply.post]
    command = "echo"
    args = ["post-apply-hook"]

    [hooks.add.post]
    script = "post-add-hook.ps1'
    ```

When running hooks, the `CHEZMOI=1` and `CHEZMOI_*` environment variables will
be set. `CHEZMOI_COMMAND` is set to the chezmoi command being run,
`CHEZMOI_COMMAND_DIR` is set to the directory where chezmoi was run from, and
`CHEZMOI_ARGS` contains the full arguments to chezmoi, starting with the path to
chezmoi's executable.

[interpreters]: /reference/configuration-file/interpreters.md
````

## File: assets/chezmoi.io/docs/reference/configuration-file/index.md
````markdown
# Configuration file

chezmoi searches for its configuration file according to the [XDG Base Directory
Specification][xdg]. The base name of the config file is `chezmoi`. If multiple
configuration file formats are present, chezmoi will report an error.

--8<-- "config-format.md"

In most installations, the config file will be read from
`$HOME/.config/chezmoi/chezmoi.$FORMAT`
(`%USERPROFILE%/.config/chezmoi/chezmoi.$FORMAT`), where `$FORMAT` is one of
`json`, `jsonc`, `toml`, or `yaml`. The config file can be set explicitly with
the `--config` command line option. By default, the format is detected based on
the extension of the config file name, but can be overridden with the
`--config-format` command line option.

## Examples

=== "JSON"

    ```json title="~/.config/chezmoi/chezmoi.json"
    {
        "sourceDir": "/home/user/.dotfiles",
        "git": {
            "autoPush": true
        }
    }
    ```

=== "JSONC"

    ```jsonc title="~/.config/chezmoi/chezmoi.jsonc"
    {
        // The chezmoi source files are stored here
        "sourceDir": "/home/user/.dotfiles",
        "git": {
            "autoPush": true
        }
    }
    ```

=== "TOML"

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    sourceDir = "/home/user/.dotfiles"
    [git]
        autoPush = true
    ```

=== "YAML"

    ```yaml title="~/.config/chezmoi/chezmoi.yaml"
    sourceDir: /home/user/.dotfiles
    git:
        autoPush: true
    ```

[xdg]: https://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html
[json]: https://www.json.org/json-en.html
[toml]: https://github.com/toml-lang/toml
[yaml]: https://yaml.org/
````

## File: assets/chezmoi.io/docs/reference/configuration-file/interpreters.md
````markdown
# Interpreters

<!-- FIXME: some of the following needs to be moved to the how-to -->

The execution of scripts and hooks on Windows depends on the file extension.
Windows will natively execute scripts with a `.bat`, `.cmd`, `.com`, and `.exe`
extensions. Other extensions require an interpreter, which must be in your
`%PATH%`.

The default script interpreters are:

| Extension | Command      | Arguments       |
| --------- | ------------ | --------------- |
| `.nu`     | `nu`         | *none*          |
| `.pl`     | `perl`       | *none*          |
| `.py`     | `python3`    | *none*          |
| `.ps1`    | `pwsh`       | `-NoLogo -File` |
| `.rb`     | `ruby`       | *none*          |

Script interpreters can be added or overridden by adding the corresponding
extension (without the leading dot) as a key under the `interpreters`
section of the configuration file.

!!! note

    The leading `.` is dropped from *extension*, for example to specify the
    interpreter for `.pl` files you configure `interpreters.pl` (where `.`
    in this case just means "a child of" in the configuration file, however
    that is specified in your preferred format).

!!! example

    To change the Python interpreter to `C:\Python39\python3.exe` and add a
    Tcl/Tk interpreter, include the following in your config file:

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    [interpreters.py]
        command = 'C:\Python39\python3.exe'
    [interpreters.tcl]
        command = "tclsh"
    ```

    Or if using YAML:

    ```yaml title="~/.config/chezmoi/chezmoi.yaml"
    interpreters:
      py:
        command: "C:\Python39\python3.exe"
      tcl:
        command: "tclsh"
    ```

    Note that the TOML version can also be written like this, which
    resembles the YAML version more and makes it clear that the key
    for each file extension should not have a leading `.`:

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    [interpreters]
    py = { command = 'C:\Python39\python3.exe' }
    tcl = { command = "tclsh" }
    ```

!!! info "PowerShell Core Installation"

    PowerShell Core (`pwsh`) must be installed separately on most systems.
    If you don't have it installed:

    - **Windows**: Download from [PowerShell releases](https://github.com/PowerShell/PowerShell/releases)
      or install via `winget install Microsoft.PowerShell`
    - **Linux/macOS**: Follow instructions at [Installing PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell)

!!! note

    chezmoi defaults to PowerShell Core (`pwsh`) for `.ps1` scripts as it
    provides better UTF-8 support and cross-platform compatibility. On Windows,
    if `pwsh` is not available, chezmoi will automatically fall back to Windows
    PowerShell (`powershell`).

    To explicitly use Windows PowerShell instead of the automatic selection,
    include the following in your config file:

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    [interpreters.ps1]
        command = "powershell"
        args = ["-NoLogo"]
    ```

If the script in the source state is a template (with a `.tmpl` extension), then
chezmoi will strip the `.tmpl` extension and use the next remaining extension to
determine the interpreter to use.
````

## File: assets/chezmoi.io/docs/reference/configuration-file/pinentry.md
````markdown
# pinentry

By default, chezmoi will request passwords from the terminal.

If the `--no-tty` option is passed, then chezmoi will instead read passwords
from the standard input.

Otherwise, if the configuration variable `pinentry.command` is set then chezmoi
will instead used the given command to read passwords, assuming that it follows
the [Assuan protocol (PDF)][assuan] like [GnuPG's pinentry][pinentry]. The
configuration variable `pinentry.args` specifies extra arguments to be passed to
`pinentry.command` and the configuration variable `pinentry.options` specifies
extra options to be set. The default `pinentry.options` is
`["allow-external-password-cache"]`.

!!! example

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    [pinentry]
        command = "pinentry"
    ```

[assuan]: https://www.gnupg.org/documentation/manuals/assuan.pdf
[pinentry]: https://www.gnupg.org/related_software/pinentry/index.html
````

## File: assets/chezmoi.io/docs/reference/configuration-file/textconv.md
````markdown
# textconv

A section called `textconv` in the configuration file controls how file contents
are modified before being passed to diff.

The `textconv` must contain an array of objects where each object has the
following properties:

| Name      | Type     | Description                   |
| --------- | -------- | ----------------------------- |
| `pattern` | string   | Target path pattern to match  |
| `command` | string   | Command to transform contents |
| `args`    | []string | Extra arguments to command    |

Files whose target path matches `pattern` are transformed by passing them to the
standard input of `command` with `args`, and new contents are read from the
command's standard output.

If a target path does not match any patterns then the file contents are passed
unchanged to diff. If a target path matches multiple patterns then element with
the longest `pattern` is used.
````

## File: assets/chezmoi.io/docs/reference/configuration-file/umask.md
````markdown
# umask

By default, chezmoi uses your current umask as set by your operating system and
shell. chezmoi only stores crude permissions in its source state, namely in the
`executable`  and `private` attributes, corresponding to the umasks of `0o111`
and `0o077` respectively.

For machine-specific control of umask, set the `umask` configuration variable in
chezmoi's configuration file.

!!! example

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    umask = 0o22
    ```
````

## File: assets/chezmoi.io/docs/reference/configuration-file/warnings.md
````markdown
# Warnings

By default, chezmoi will warn you when it encounters potential problems. Some of
these warnings can be suppressed by setting values in configuration file.

| Variable                       | Type | Default | Description                                    |
| ------------------------------ | ---- | ------- | ---------------------------------------------- |
| `configFileTemplateHasChanged` | bool | `true`  | Warn when the config file template has changed |

!!! example

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    [warnings]
        configFileTemplateHasChanged = false
    ```
````

## File: assets/chezmoi.io/docs/reference/special-directories/chezmoidata.md
````markdown
# `.chezmoidata/`

If any `.chezmoidata/` directories exist in the source state, all files within
them are interpreted as structured static data in the given formats. This data
can then be used in templates. See also [`.chezmoidata.$FORMAT`][data-format].

--8<-- "config-format.md"

!!! info

    The files in the `.chezmoidata` directories all *merge* to the root of the
    data dictionary and are read in lexical (alphabetic) filesystem order. This
    applies both within `.chezmoidata` directories and between `.chezmoidata`
    directories.

    As an example, if I have a `.chezmoidata` directory in my `dot_config`
    source directory, the files within will be merged according to the sort
    order of the files:

    === "JSON"

        ```json title="dot_config/.chezmoidata/zed.json"
        { "z": { "z": 3 } }
        ```

    === "JSONC"

        ```jsonc title="dot_config/.chezmoidata/alpha.jsonc"
        { "z": { "z": 4 } }
        ```

    === "TOML"

        ```toml title="dot_config/.chezmoidata/beta.toml"
        z.x = 1
        ```

    === "YAML"

        ```toml title="dot_config/.chezmoidata/gamma.yaml"
        z:
          y: 2
        ```

    The output of `chezmoi data` will include the following merged `z`
    dictionary. Note that the value in `.chezmoidata/zed.json` overwrote the
    value in `.chezmoidata/alpha.jsonc` because of the lexical file sorting.

    ```json
    {
      "z": {
        "x": 1,
        "y": 2,
        "z": 3
      }
    }
    ```

    Only dictionaries are merged; all other values (in particular lists) are
    replaced.

!!! warning

    Files in `.chezmoidata` directories cannot be templates because they must be
    present prior to the start of the template engine. Dynamic machine data
    should be set in the `data` section of [`.chezmoi.$FORMAT.tmpl`][config].
    Dynamic environment data should be read from templates using the
    [`output`][output], [`fromJson`][fromjson], [`fromYaml`][fromyaml], or
    similar functions.

[data-format]: /reference/special-files/chezmoidata-format.md
[config]: /reference/special-files/chezmoi-format-tmpl.md
[fromjson]: /reference/templates/functions/fromJson.md
[fromyaml]: /reference/templates/functions/fromYaml.md
[output]: /reference/templates/functions/output.md
````

## File: assets/chezmoi.io/docs/reference/special-directories/chezmoiexternals.md
````markdown
# `.chezmoiexternals/`

If any `.chezmoiexternals/` directories exist in the source state, then all
files in this directory are treated as [`.chezmoiexternal.<format>`][external]
files relative to the source directory.

!!! warning

    `.chezmoiexternals/` directories do not support externals for subdirectories
    within the `.chezmoiexternals/` directories. See [#4274][issue-4274] for
    details.

[external]: /reference/special-files/chezmoiexternal-format.md
[issue-4274]: https://github.com/twpayne/chezmoi/issues/4274
````

## File: assets/chezmoi.io/docs/reference/special-directories/chezmoiscripts.md
````markdown
# `.chezmoiscripts/`

If a directory called `.chezmoiscripts/` exists in the root of the source
directory, then any scripts in it are executed as normal scripts without
creating a corresponding directory in the target state. The `run_` attribute is
still required.
````

## File: assets/chezmoi.io/docs/reference/special-directories/chezmoitemplates.md
````markdown
# `.chezmoitemplates/`

If any directory called `.chezmoitemplates/` exists in the source state, then
all files in this directory are available as templates with a name equal to the
relative path to the `.chezmoitemplates/` directory.

The [`template` action][action] or [`includeTemplate` function][function] can be
used to include these templates in another template. The context value (`.`)
must be set explicitly if needed, otherwise the template will be executed with
`nil` context data.

!!! example

    Given:

    ``` title="~/.local/share/chezmoi/.chezmoitemplates/foo"
    {{ if true }}bar{{ end }}
    ```

    ``` title="~/.local/share/chezmoi/dot_file.tmpl"
    {{ template "foo" . }}
    ```

    The target state of `.file` will be `bar`.

While `.chezmoitemplates/` directories can reside anywhere in the source state,
it easiest to manage a single directory in the root of your source directory.

[action]: https://pkg.go.dev/text/template#hdr-Actions
[function]: /reference/templates/functions/includeTemplate.md
````

## File: assets/chezmoi.io/docs/reference/special-directories/index.md
````markdown
# Special directories

All directories in the source state whose name begins with `.` are ignored by
default, unless they are one of the special directories listed here. All of
these directories are optional and are evaluated in a specific order described
in [special files][special-files].

- The files in [`.chezmoidata/`][data-dir] directories are read in lexical order
  with any [`.chezmoidata.$FORMAT`][data] files in the source state.

- The files in [`.chezmoitemplates/`][templates] are made available for use in
  source templates.

- The files in [`.chezmoiscripts/`][scripts] are read, templated, and according
  to their phase attributes (`run_after_`, `run_before_`, etc.) and lexical
  ordering.

- Files in [`.chezmoiexternals/`][externals-dir] are read in lexical order with
  any [`.chezmoiexternal.$FORMAT`][external] files.

[data-dir]: /reference/special-directories/chezmoidata.md
[data]: /reference/special-files/chezmoidata-format.md
[external]: /reference/special-files/chezmoiexternal-format.md
[externals-dir]: /reference/special-directories/chezmoiexternals.md
[scripts]: /reference/special-directories/chezmoiscripts.md
[templates]: /reference/special-directories/chezmoitemplates.md
[special-files]: /reference/special-files/index.md
````

## File: assets/chezmoi.io/docs/reference/special-files/chezmoi-format-tmpl.md
````markdown
# `.chezmoi.$FORMAT.tmpl`

If a file called `.chezmoi.$FORMAT.tmpl` exists in the root of the source state
then [`chezmoi init`][init] will use it to create or update the chezmoi config
file. `$FORMAT` must be one of the supported config file formats.

This template differs from source state templates because this template is
executed prior to the reading of the source state.

| Feature                                            | Available? |
| -------------------------------------------------- | ---------- |
| data in the [config file][config]                  | ✅         |
| data in [`.chezmoidata.$FORMAT`][data-files] files | 🚫         |
| data in [`.chezmoidata/`][data-dirs] directories   | 🚫         |
| templates in [`.chezmoitemplates`][templates]      | 🚫         |
| [template functions][functions]                    | ✅         |
| [init functions][init-functions]                   | ✅         |

!!! example

    ``` title="~/.local/share/chezmoi/.chezmoi.yaml.tmpl"
    {{ $email := promptStringOnce . "email" "What is your email address" -}}

    data:
        email: {{ $email | quote }}
    ```

--8<-- "config-format.md"

!!! info

    This file will also be used to update the config file when a command
    supports the `--init` flag, such as `chezmoi update --init`.

[config]: /reference/configuration-file/index.md
[data-dirs]: /reference/special-directories/chezmoidata.md
[data-files]: /reference/special-files/chezmoidata-format.md
[functions]: /reference/templates/functions/index.md
[init-functions]: /reference/templates/init-functions/index.md
[init]: /reference/commands/init.md
[templates]: /reference/special-directories/chezmoitemplates.md
````

## File: assets/chezmoi.io/docs/reference/special-files/chezmoidata-format.md
````markdown
# `.chezmoidata.$FORMAT`

If `.chezmoidata.$FORMAT` files exist in the source state, they are interpreted
as structured static data in the given format. This data can then be used in
templates. See also [`.chezmoidata/`][data-dir].

!!! example

    If `.chezmoidata.toml` contains the following:

    ```toml title="~/.local/share/chezmoi/.chezmoidata.toml"
    fontSize = 12
    ```

    Then the `.fontSize` variable is available in templates, e.g.

    ```
    FONT_SIZE={{ .fontSize }}
    ```

    Will result in:

    ```
    FONT_SIZE=12
    ```

--8<-- "config-format.md"

!!! info

    There may be multiple `.chezmoidata.$FORMAT` files in the source state. They
    all *merge* to the root of the data dictionary and they are read in lexical
    (alphabetic) filesystem order.

    As an example, if I have four `.chezmoidata.$FORMAT` files in my
    `dot_config` source directory, they will be merged according to the sort
    order of the files:

    === "JSON"

        ```json title="dot_config/.chezmoidata.json"
        { "z": { "z": 3 } }
        ```

    === "JSONC"

        ```jsonc title="dot_config/.chezmoidata.jsonc"
        { "z": { "z": 4 } }
        ```

    === "TOML"

        ```toml title="dot_config/.chezmoidata.toml"
        z.x = 1
        ```

    === "YAML"

        ```toml title="dot_config/.chezmoidata.yaml"
        z:
          y: 2
        ```

    The output of `chezmoi data` will include the following merged `z`
    dictionary. Note that the value in `.chezmoidata.jsonc` overwrote the value
    in `.chezmoidata.json` because of the lexical file sorting.

    ```json
    {
      "z": {
        "x": 1,
        "y": 2,
        "z": 4
      }
    }
    ```

    Only dictionaries are merged; all other values (in particular lists) are
    replaced.

!!! warning

    `.chezmoidata.$FORMAT` files cannot be templates because they must be
    present prior to the start of the template engine. Dynamic machine data
    should be set in the `data` section of [`.chezmoi.$FORMAT.tmpl`][config].
    Dynamic environment data should be read from templates using the
    [`output`][output], [`fromJson`][fromjson], [`fromYaml`][fromyaml], or
    similar functions.

[config]: /reference/special-files/chezmoi-format-tmpl.md
[data-dir]: /reference/special-directories/chezmoidata.md
[fromjson]: /reference/templates/functions/fromJson.md
[fromyaml]: /reference/templates/functions/fromYaml.md
[output]: /reference/templates/functions/output.md
````

## File: assets/chezmoi.io/docs/reference/special-files/chezmoiexternal-format.md
````markdown
# `.chezmoiexternal.$FORMAT{,.tmpl}`

If a file called `.chezmoiexternal.$FORMAT` (with an optional `.tmpl` extension)
exists anywhere in the source state (either `~/.local/share/chezmoi` or
directory defined inside `.chezmoiroot`), it is interpreted as a list of
external files and archives to be included as if they were in the source state.
See also [`.chezmoiexternals/` directories][external-dir].

`$FORMAT` must be one of chezmoi's supported configuration file formats.

--8<-- "config-format.md"

`.chezmoiexternal.$FORMAT` is interpreted as a template, whether or not it has a
`.tmpl` extension. This allows different externals to be included on different
machines.

If a `.chezmoiexternal.$FORMAT` file is located in an ignored directory (one
listed in [`.chezmoiignore`][ignore]), all entries within the file are also
ignored.

Entries are indexed by target name relative to the directory of the
`.chezmoiexternal.$FORMAT` file, and must have a `type` and a `url` and/or a
`urls` field. `type` can be either `file`, `archive`, `archive-file`, or
`git-repo`. If the entry's parent directories do not already exist in the source
state then chezmoi will create them as regular directories.

Entries may have the following fields:

| Variable                     | Type     | Default value | Description                                                      |
| ---------------------------- | -------- | ------------- | ---------------------------------------------------------------- |
| `type`                       | string   | *none*        | External type (`file`, `archive`, `archive-file`, or `git-repo`) |
| `decompress`                 | string   | *none*        | Decompression for file                                           |
| `encrypted`                  | bool     | `false`       | Whether the external is encrypted                                |
| `exact`                      | bool     | `false`       | Add `exact_` attribute to directories in archive                 |
| `exclude`                    | []string | *none*        | Patterns to exclude from archive                                 |
| `executable`                 | bool     | `false`       | Add `executable_` attribute to file                              |
| `private`                    | bool     | `false`       | Add `private_` attribute to file                                 |
| `readonly`                   | bool     | `false`       | Add `readonly_` attribute to file                                |
| `format`                     | string   | *autodetect*  | Format of archive                                                |
| `path`                       | string   | *none*        | Path to file in archive                                          |
| `include`                    | []string | *none*        | Patterns to include from archive                                 |
| `refreshPeriod`              | duration | `0`           | Refresh period                                                   |
| `stripComponents`            | int      | `0`           | Number of leading directory components to strip from archives    |
| `url`                        | string   | *none*        | URL                                                              |
| `urls`                       | []string | *none*        | Extra URLs to try, in order                                      |
| `checksum.sha256`            | string   | *none*        | Expected SHA256 checksum of data                                 |
| `checksum.sha384`            | string   | *none*        | Expected SHA384 checksum of data                                 |
| `checksum.sha512`            | string   | *none*        | Expected SHA512 checksum of data                                 |
| `checksum.size`              | int      | *none*        | Expected size of data                                            |
| `clone.args`                 | []string | *none*        | Extra args to `git clone`                                        |
| `filter.command`             | string   | *none*        | Command to filter contents                                       |
| `filter.args`                | []string | *none*        | Extra args to command to filter contents                         |
| `pull.args`                  | []string | *none*        | Extra args to `git pull`                                         |
| `archive.extractAppleDouble` | bool     | `false`       | If `true`, AppleDouble files are extracted                       |

`url` must be an `https://`, `http://`, or `file://` URL. If `urls` is specified
then they are tried in order and the first URL that succeeds is used.

If any of the optional `checksum.sha256`, `checksum.sha384`, or
`checksum.sha512` fields are set, chezmoi will verify that the downloaded data
has the given checksum.

The optional boolean `encrypted` field specifies whether the file or archive is
encrypted.

The optional string `decompress` specifies how the file should be decompressed.
Supported compression formats are `bzip2`, `gzip`, `xz`, and `zstd`. Note the
`.rar` and `.zip` files are archives and you must use the `archive-file` type to
extract a single file from a `.rar` or `.zip` archive.

If optional string `filter.command` and array of strings `filter.args` are
specified, the file or archive is filtered by piping it into the command's
standard input and reading the command's standard output.

If `type` is `file` then the target is a file with the contents of `url`. The
optional boolean field `executable` may be set, in which case the target file
will be executable.

If `type` is `archive` then the target is a directory with the contents of the
archive at `url`. The optional boolean field `exact` may be set, in which case
the directory and all subdirectories will be treated as exact directories, i.e.
`chezmoi apply` will remove entries not present in the archive. The optional
integer field `stripComponents` will remove leading path components from the
members of archive. The optional string field `format` sets the archive format.
The supported archive formats are `tar`, `tar.gz`, `tgz`, `tar.bz2`, `tbz2`,
`xz`, `.tar.zst`, and `zip`. If `format` is not specified then chezmoi will
guess the format using firstly the path of the URL and secondly its contents.

When `type` is `archive` or `archive-file`, the optional setting
`archive.extractAppleDouble` controls whether [AppleDouble][appledouble] files
are extracted. It is `false` by default, so AppleDouble files will not be
extracted.

The optional `include` and `exclude` fields are lists of patterns specify which
archive members to include or exclude respectively. Patterns match paths in the
archive, not the target state. chezmoi uses the following algorithm to determine
whether an archive member is included:

1. If the archive member name matches any `exclude` pattern, then the archive
   member is excluded. In addition, if the archive member is a directory, then
   all contained files and sub-directories will be excluded, too (recursively).
2. Otherwise, if the archive member name matches any `include` pattern, then the
   archive member is included.
3. Otherwise, if only `include` patterns were specified then the archive member
   is excluded.
4. Otherwise, if only `exclude` patterns were specified then the archive member
   is included.
5. Otherwise, the archive member is included.

Excluded archive members do not generate source state entries, and, if they are
directories, all of their children are also excluded.

If `type` is `archive-file` then the target is a file or symlink with the
contents of the entry `path` in the archive at `url`. The optional integer field
`stripComponents` will remove leading path components from the members of the
archive before comparing them with `path`. The behavior of `format` is the same
as for `archive`. If `executable` is `true` then chezmoi will set the executable
bits on the target file, even if they are not set in the archive.

!!! info

    Be sure to check that you have the correct `path` for the file in your archive.
    You can use your archive tooling to check for the correct paths.  For example:

    ```console
    $ tar tzf eza_x86_64-unknown-linux-gnu.tar.gz
    ./eza
    $ tar tzf zellij-x86_64-unknown-linux-musl.tar.gz
    zellij
    ```

    Notice how `path = "zellij"` in the configuration does not include a leading `./`.

    ```toml title="~/.local/share/chezmoi/.chezmoiexternal.toml"
    [".local/bin/zellij"]
        type = "archive-file"
        url = {{ gitHubLatestReleaseAssetURL "zellij-org/zellij" "zellij-x86_64-unknown-linux-musl.tar.gz" | quote }}
        executable = true
        path = "zellij"
    [".local/bin/eza"]
        type = "archive-file"
        url = {{ gitHubLatestReleaseAssetURL "eza-community/eza" "eza_x86_64-unknown-linux-gnu.tar.gz" | quote }}
        executable = true
        path = "./eza"
    ```

If `type` is `git-repo` then chezmoi will run `git clone $URL $TARGET_NAME` with
the optional `clone.args` if the target does not exist. If the target exists,
then chezmoi will run `git pull` with the optional `pull.args` to update the
target.

For `file` and `archive` externals, chezmoi will cache downloaded URLs. The
optional duration `refreshPeriod` field specifies how often chezmoi will
re-download the URL. The default is zero meaning that chezmoi will never
re-download unless forced. To force chezmoi to re-download URLs, pass the
`-R`/`--refresh-externals` flag. Suitable refresh periods include one day
(`24h`), one week (`168h`), or four weeks (`672h`).

!!! example

    ```toml title="~/.local/share/chezmoi/.chezmoiexternal.toml"
    [".vim/autoload/plug.vim"]
        type = "file"
        url = "https://raw.githubusercontent.com/junegunn/vim-plug/master/plug.vim"
        refreshPeriod = "168h"
    [".oh-my-zsh"]
        type = "archive"
        url = "https://github.com/ohmyzsh/ohmyzsh/archive/master.tar.gz"
        exact = true
        stripComponents = 1
        refreshPeriod = "168h"
    [".oh-my-zsh/custom/plugins/zsh-syntax-highlighting"]
        type = "archive"
        url = "https://github.com/zsh-users/zsh-syntax-highlighting/archive/master.tar.gz"
        exact = true
        stripComponents = 1
        refreshPeriod = "168h"
    [".oh-my-zsh/custom/themes/powerlevel10k"]
        type = "archive"
        url = "https://github.com/romkatv/powerlevel10k/archive/v1.15.0.tar.gz"
        exact = true
        stripComponents = 1
    [".local/bin/age"]
        type = "archive-file"
        url = "https://github.com/FiloSottile/age/releases/download/v1.1.1/age-v1.1.1-{{ .chezmoi.os }}-{{ .chezmoi.arch }}.tar.gz"
        path = "age/age"
    ["www/adminer/plugins"]
        type = "archive"
        url = "https://api.github.com/repos/vrana/adminer/tarball"
        refreshPeriod = "744h"
        stripComponents = 2
        include = ["*/plugins/**"]
    ```

    Some more examples can be found in the [user guide][elsewhere].

!!! info

    Externals may be set up with a private Git repository. This must be done
    with an SSH URL. The SSH key should be configured in a `before_` script;
    and possible errors can be avoided by using [`stat`][stat]:

    ```toml title="~/.local/share/chezmoi/.chezmoiexternal.toml"
    {{ if stat (joinPath .chezmoi.homeDir ".ssh" "id_rsa") }}
    [".path/to/private/repo"]
    type = "git-repo"
    url = "git@private.com:org/repo.git"
    {{ end }}
    ```

[ignore]: /reference/special-files/chezmoiignore.md
[external-dir]: /reference/special-directories/chezmoiexternals.md
[elsewhere]: /user-guide/include-files-from-elsewhere.md
[appledouble]: https://en.wikipedia.org/wiki/AppleSingle_and_AppleDouble_formats
[stat]: /reference/templates/functions/stat.md
````

## File: assets/chezmoi.io/docs/reference/special-files/chezmoiignore.md
````markdown
# `.chezmoiignore{,.tmpl}`

If a file called `.chezmoiignore` (with an optional `.tmpl` extension) exists in
the source state then it is interpreted as a set of patterns to ignore. Patterns
are matched using [`doublestar.Match`][match] and match against the target path,
not the source path.

Patterns can be excluded by prefixing them with a `!` character. All excludes
take priority over all includes.

Comments in `.chezmoiignore` files are introduced with the `#` character and run
to the end of the line. If there is a `#` character introduced after the
beginning of the line, it must be preceded by whitespace to be recognized as
a comment and not part of the file.

`.chezmoiignore` is interpreted as a template, whether or not it has a `.tmpl`
extension. This allows different files to be ignored on different machines.

`.chezmoiignore` files in source state subdirectories apply only to that
subdirectory.

!!! example

    ``` title="~/.local/share/chezmoi/.chezmoiignore"
    README.md

    *.txt   # ignore *.txt in the target directory
    */*.txt # ignore *.txt in subdirectories of the target directory
            # but not in subdirectories of subdirectories;
            # so a/b/c.txt would *not* be ignored

    */*.org# # Ignore org-mode backup files that end with `#`

    backups/   # ignore the backups folder, but not its contents
    backups/** # ignore the contents of backups folder but not the folder itself

    {{- if ne .email "firstname.lastname@company.com" }}
    # Ignore .company-directory unless configured with a company email
    .company-directory # note that the pattern is not dot_company-directory
    {{- end }}

    {{- if ne .email "me@home.org" }}
    .personal-file
    {{- end }}

    {{- if eq .chezmoi.os "windows" }}
    Documents/*
    !Documents/*PowerShell/ # ignore a folder, except for Windows PowerShell profiles
    {{- end }}
    ```

[match]: https://pkg.go.dev/github.com/bmatcuk/doublestar/v4#Match
````

## File: assets/chezmoi.io/docs/reference/special-files/chezmoiremove.md
````markdown
# `.chezmoiremove{,.tmpl}`

If a file called `.chezmoiremove` (with an optional `.tmpl` extension) exists in
the source state then it is interpreted as a list of targets to remove.
`.chezmoiremove` is interpreted as a template, whether or not it has a `.tmpl`
extension.
````

## File: assets/chezmoi.io/docs/reference/special-files/chezmoiroot.md
````markdown
# `.chezmoiroot`

If a file called `.chezmoiroot` exists in the root of the source directory then
the source state is read from the directory specified in `.chezmoiroot`
interpreted as a relative path to the source directory. `.chezmoiroot` is read
before all other files in the source directory.

!!! warning

    If you use this approach, you must move all other "source root" files such
    as [`.chezmoi.$FORMAT.tmpl`][config] into your new root.

[config]: /reference/special-files/chezmoi-format-tmpl.md
````

## File: assets/chezmoi.io/docs/reference/special-files/chezmoiversion.md
````markdown
# `.chezmoiversion`

If a file called `.chezmoiversion` exists anywhere in the source directory (not
just the source state), then its contents are interpreted as a semantic version
defining the minimum version of chezmoi required to interpret the source state
correctly. chezmoi will refuse to interpret the source state if the current
version is too old.

This file is evaluated before any operation.

!!! example

    ``` title="~/.local/share/chezmoi/.chezmoiversion"
    2.50.0
    ```
````

## File: assets/chezmoi.io/docs/reference/special-files/index.md
````markdown
# Special files

All files in the source directory whose name begins with `.` are ignored by
default, unless they are one of the special files listed here. All of these
files are optional and are evaluated in a specific order.

1. [`.chezmoiroot`][root] is read from the root of the source directory before
   anything other file, setting the source state path. The location of all other
   files, except `.chezmoiversion`, is relative to the source state path.

2. [`.chezmoi.$FORMAT.tmpl`][config] is used by [`chezmoi init`][init] to
   prepare or update the chezmoi config file. This is also used when the command
   supports the `--init` flag, such as `chezmoi apply --init`. This will be
   applied prior to any remaining special files or directories.

3. Data files ([`.chezmoidata.$FORMAT`][data] files or files in
   [`.chezmoidata/` directories][data-dir]) are read before any templates are
   processed so that data contained within are available to the templates.

4. [`.chezmoitemplates/`][templates-dir] directories are made available for use
   in source templates.

5. [`.chezmoiignore`][ignore] determines files and directories that should be
   ignored.

6. [`.chezmoiremove`][remove] determines files that should be removed during an
   apply.

7. External sources ([`.chezmoiexternal.$FORMAT`][external] or files in
   [`.chezmoiexternals/`][externals-dir]) are read in lexical order to include
   external files and archives as if they were in the source state.

8. [`.chezmoiversion`][version] is processed before any operation is applied, to
   ensure that the running version of chezmoi is new enough.

[config]: /reference/special-files/chezmoi-format-tmpl.md
[data-dir]: /reference/special-directories/chezmoidata.md
[data]: /reference/special-files/chezmoidata-format.md
[external-dir]: /reference/special-directories/chezmoiexternals.md
[external]: /reference/special-files/chezmoiexternal-format.md
[externals-dir]: /reference/special-directories/chezmoiexternals.md
[ignore]: /reference/special-files/chezmoiignore.md
[init]: /reference/commands/init.md
[remove]: /reference/special-files/chezmoiremove.md
[root]: /reference/special-files/chezmoiroot.md
[templates-dir]: /reference/special-directories/chezmoitemplates.md
[version]: /reference/special-files/chezmoiversion.md
````

## File: assets/chezmoi.io/docs/reference/templates/1password-functions/index.md
````markdown
# 1Password functions

The `onepassword*` template functions return structured data from
[1Password][1p] using the [1Password CLI][op] (`op`).

!!! info

    When using the 1Password CLI with biometric authentication, chezmoi derives
    values from `op account list` that can resolves into the appropriate
    1Password *account-uuid*.

    As an example, if `op account list --format=json` returns the following
    structure:

    ```json
    [
      {
        "url": "account1.1password.ca",
        "email": "my@email.com",
        "user_uuid": "some-user-uuid",
        "account_uuid": "some-account-uuid"
      }
    ]
    ```

    The following values can be used in the `account` parameter and the value
    `some-account-uuid` will be passed as the `--account` parameter to `op`.

    - `some-account-uuid`
    - `some-user-uuid`
    - `account1.1password.ca`
    - `account1`
    - `my@email.com`
    - `my`
    - `my@account1.1password.ca`
    - `my@account1`

    If there are multiple accounts and any value exists more than once, that
    value will be removed from the account mapping. That is, if you are signed
    into `my@email.com` and `your@email.com` for `account1.1password.ca`, then
    `account1.1password.ca` will not be a valid lookup value, but `my@account1`,
    `my@account1.1password.ca`, `your@account1`, and
    `your@account1.1password.ca` would all be valid lookups.

!!! warning

    chezmoi has experimental support for [1Password secrets
    automation][automation] modes. These modes change how the 1Password CLI
    works and affect all functions. Most notably, `account` parameters are not
    allowed on all 1Password template functions.

[1p]: https://1password.com/
[op]: https://developer.1password.com/docs/cli
[automation]: /user-guide/password-managers/1password.md#secrets-automation
````

## File: assets/chezmoi.io/docs/reference/templates/1password-functions/onepassword.md
````markdown
# `onepassword` *uuid* [*vault* [*account*]]

`onepassword` returns structured data from [1Password][1p] using the
[1Password CLI][op] (`op`). *uuid* is passed to
`op item get $UUID --format json` and the output from `op` is parsed as JSON.
The output from `op` is cached so calling `onepassword` multiple times with the
same *uuid* will only invoke `op` once. If the optional *vault* is supplied, it
will be passed along to the `op item get` call, which can significantly improve
performance. If the optional *account* is supplied, it will be passed along to
the `op item get` call, which will help it look in the right account, in case
you have multiple accounts (e.g., personal and work accounts).

If there is no valid session in the environment, by default you will be
interactively prompted to sign in.

The 1password CLI command can be set with the `onePassword.command` config
variable, and extra arguments can be specified with the `onePassword.args`
config variable.

!!! example

    ```
    {{ (onepassword "$UUID").fields[1].value }}
    {{ (onepassword "$UUID" "$VAULT_UUID").fields[1].value }}
    {{ (onepassword "$UUID" "$VAULT_UUID" "$ACCOUNT_NAME").fields[1].value }}
    {{ (onepassword "$UUID" "" "$ACCOUNT_NAME").fields[1].value }}
    ```

    A more robust way to get a password field would be something like:

    ```
    {{ range (onepassword "$UUID").fields -}}
    {{   if and (eq .label "password") (eq .purpose "PASSWORD") -}}
    {{     .value -}}
    {{   end -}}
    {{ end }}
    ```

!!! warning

    When using [1Password secrets automation][automation], the *account*
    parameter is not allowed.

[1p]: https://1password.com/
[op]: https://support.1password.com/command-line-getting-started/
[automation]: /user-guide/password-managers/1password.md#secrets-automation
````

## File: assets/chezmoi.io/docs/reference/templates/1password-functions/onepasswordDetailsFields.md
````markdown
# `onepasswordDetailsFields` *uuid* [*vault* [*account*]]

`onepasswordDetailsFields` returns structured data from [1Password][1p] using
the [1Password CLI][op] (`op`). *uuid* is passed to `op get item $UUID`, the
output from `op` is parsed as JSON, and elements of `details.fields` are
returned as a map indexed by each field's `id` (if set) or `label` (if set and
`id` is not present).

If there is no valid session in the environment, by default you will be
interactively prompted to sign in.

The output from `op` is cached so calling `onepasswordDetailsFields` multiple
times with the same *uuid* will only invoke `op` once. If the optional
*vault* is supplied, it will be passed along to the `op get` call, which
can significantly improve performance. If the optional *account* is
supplied, it will be passed along to the `op get` call, which will help it look
in the right account, in case you have multiple accounts (e.g. personal and work
accounts).

!!! example

    ```
    {{ (onepasswordDetailsFields "$UUID").password.value }}
    {{ (onepasswordDetailsFields "$UUID" "$VAULT_UUID").password.value }}
    {{ (onepasswordDetailsFields "$UUID" "$VAULT_UUID" "$ACCOUNT_NAME").password.value }}
    {{ (onepasswordDetailsFields "$UUID" "" "$ACCOUNT_NAME").password.value }}
    ```

!!! example

    Given the output from `op`:

    ```json
    {
        "uuid": "$UUID",
        "details": {
            "fields": [
                {
                    "designation": "username",
                    "name": "username",
                    "type": "T",
                    "value": "exampleuser"
                },
                {
                    "designation": "password",
                    "name": "password",
                    "type": "P",
                    "value": "examplepassword"
                }
            ]
        }
    }
    ```

    the return value of `onepasswordDetailsFields` will be the map:

    ```json
    {
        "username": {
            "designation": "username",
            "name": "username",
            "type": "T",
            "value": "exampleuser"
        },
        "password": {
            "designation": "password",
            "name": "password",
            "type": "P",
            "value": "examplepassword"
        }
    }
    ```

!!! warning

    When using [1Password secrets automation][automation], the *account*
    parameter is not allowed.

[1p]: https://1password.com/
[op]: https://support.1password.com/command-line-getting-started/
[automation]: /user-guide/password-managers/1password.md#secrets-automation
````

## File: assets/chezmoi.io/docs/reference/templates/1password-functions/onepasswordDocument.md
````markdown
# `onepasswordDocument` *uuid* [*vault* [*account*]]

`onepasswordDocument` returns a document from [1Password][1p] using the
[1Password CLI][op] (`op`). *uuid* is passed to `op get document $UUID` and the
output from `op` is returned. The output from `op` is cached so calling
`onepasswordDocument` multiple times with the same *uuid* will only invoke `op`
once. If the optional *vault* is supplied, it will be passed along to the `op
get` call, which can significantly improve performance. If the optional
*account* is supplied, it will be passed along to the `op get` call, which will
help it look in the right account, in case you have multiple accounts (e.g.,
personal and work accounts).

If there is no valid session in the environment, by default you will be
interactively prompted to sign in.

!!! example

    ```
    {{- onepasswordDocument "$UUID" -}}
    {{- onepasswordDocument "$UUID" "$VAULT_UUID" -}}
    {{- onepasswordDocument "$UUID" "$VAULT_UUID" "$ACCOUNT_NAME" -}}
    {{- onepasswordDocument "$UUID" "" "$ACCOUNT_NAME" -}}
    ```

!!! warning

    When using [1Password Connect][connect], `onepasswordDocument` is not
    available.

!!! warning

    When using [1Password Service Accounts][accounts], the *account* parameter
    is not allowed.

[1p]: https://1password.com/
[op]: https://developer.1password.com/docs/cli
[connect]: /user-guide/password-managers/1password.md#1password-connect
[accounts]: /user-guide/password-managers/1password.md#1password-service-accounts
````

## File: assets/chezmoi.io/docs/reference/templates/1password-functions/onepasswordItemFields.md
````markdown
# `onepasswordItemFields` *uuid* [*vault* [*account*]]

`onepasswordItemFields` returns structured data from [1Password][1p] using the
[1Password CLI][op] (`op`). *uuid* is passed to `op item get $UUID --format
json`, the output from `op` is parsed as JSON, and each element of
`details.sections` are iterated over and any `fields` are returned as a map
indexed by each field's `n`.

If there is no valid session in the environment, by default you will be
interactively prompted to sign in.

!!! example

    The result of

    ```
    {{ (onepasswordItemFields "abcdefghijklmnopqrstuvwxyz").exampleLabel.value }}
    ```

    is equivalent to calling

    ```console
    $ op item get abcdefghijklmnopqrstuvwxyz --fields label=exampleLabel
    ```

    or

    ```console
    $ op item get abcdefghijklmnopqrstuvwxyz --fields exampleLabel
    ```

!!! example

    Given the output from `op`:

    ```json
    {
        "id": "$UUID",
        "title": "$TITLE",
        "version": 1,
        "vault": {
            "id": "$vaultUUID"
        },
        "category": "LOGIN",
        "last_edited_by": "userUUID",
        "created_at": "2022-01-12T16:29:26Z",
        "updated_at": "2022-01-12T16:29:26Z",
        "sections": [
            {
                "id": "$sectionID",
                "label": "Related Items"
            }
        ],
        "fields": [
            {
                "id": "nerlnqbfzdm5q5g6ydsgdqgdw4",
                "type": "STRING",
                "label": "exampleLabel",
                "value": "exampleValue"
            }
        ],
    }
    ```

    the return value of `onepasswordItemFields` will be the map:

    ```json
    {
        "exampleLabel": {
            "id": "string",
            "type": "D4328E0846D2461E8E455D7A07B93397",
            "label": "exampleLabel",
            "value": "exampleValue"
        }
    }
    ```

!!! warning

    When using [1Password secrets automation][automation], the *account*
    parameter is not allowed.

[1p]: https://1password.com/
[op]: https://support.1password.com/command-line-getting-started/
[automation]: /user-guide/password-managers/1password.md#secrets-automation
````

## File: assets/chezmoi.io/docs/reference/templates/1password-functions/onepasswordRead.md
````markdown
# `onepasswordRead` *url* [*account*]

`onepasswordRead` returns data from [1Password][1p] using the [1Password
CLI][op] (`op`). *url* is passed to the `op read --no-newline` command. If
*account* is specified, the extra arguments `--account $ACCOUNT` are passed to
`op`.

If there is no valid session in the environment, by default you will be
interactively prompted to sign in.

!!! example

    The result of

    ```
    {{ onepasswordRead "op://vault/item/field" }}
    ```

    is equivalent to calling

    ```console
    $ op read --no-newline op://vault/item/field
    ```

!!! warning

    When using [1Password secrets automation][automation], the *account*
    parameter is not allowed.

[1p]: https://1password.com/
[op]: https://developer.1password.com/docs/cli
[automation]: /user-guide/password-managers/1password.md#secrets-automation
````

## File: assets/chezmoi.io/docs/reference/templates/aws-secrets-manager-functions/awsSecretsManager.md
````markdown
# `awsSecretsManager` *arn*

`awsSecretsManager` returns structured data retrieved from [AWS Secrets
Manager][awssm]. *arn* specifies the `SecretId` passed to
[`GetSecretValue`][gsv]. This can either be the full ARN or the [simpler
name][name] if applicable.

[awssm]: https://aws.amazon.com/secrets-manager/
[gsv]: https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html
[name]: https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen
````

## File: assets/chezmoi.io/docs/reference/templates/aws-secrets-manager-functions/awsSecretsManagerRaw.md
````markdown
# `awsSecretsManagerRaw` *arn*

`awsSecretsManager` returns the raw string value retrieved from [AWS Secrets
Manager][awssm]. *arn* specifies the `SecretId` passed to
[`GetSecretValue`][gsv]. This can either be the full ARN or the [simpler
name][name] if applicable.

[awssm]: https://aws.amazon.com/secrets-manager/
[gsv]: https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html
[name]: https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen
````

## File: assets/chezmoi.io/docs/reference/templates/aws-secrets-manager-functions/index.md
````markdown
# AWS Secrets Manager functions

The `awsSecretsManager*` functions return data from [AWS Secrets Manager][awssm]
using the [`GetSecretValue`][gsv] API.

The profile and region are pulled from the standard environment variables and
shared config files but can be overridden by setting `awsSecretsManager.profile`
and `awsSecretsManager.region` configuration variables respectively.

[awssm]: https://aws.amazon.com/secrets-manager/
[gsv]: https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html
````

## File: assets/chezmoi.io/docs/reference/templates/azure-key-vault-functions/azureKeyVault.md
````markdown
# `azureKeyVault` *secret name* [*vault-name*]

`azureKeyVault` returns a secret value retrieved from an [Azure Key
Vault][azkv].

The mandatory `secret name` argument specifies the *name of the secret* to
retrieve.

The optional `vault name` argument specifies the *name of the vault*, if not set,
the default vault name will be used.

!!! warning

    The current implementation will always return the latest version of the secret.
    Retrieving a specific version of a secret is not supported.

[azkv]: https://learn.microsoft.com/en-us/azure/key-vault/general/
````

## File: assets/chezmoi.io/docs/reference/templates/bitwarden-functions/bitwarden.md
````markdown
# `bitwarden` [*arg*...]

`bitwarden` returns structured data retrieved from [Bitwarden][bitwarden] using
the [Bitwarden CLI][cli] (`bw`). *arg*s are passed to `bw get` unchanged and the
output from `bw get` is parsed as JSON.

The output from `bw get` is cached so calling `bitwarden` multiple times with
the same arguments will only invoke `bw` once.

!!! example

    ```
    username = {{ (bitwarden "item" "$ITEMID").login.username }}
    password = {{ (bitwarden "item" "$ITEMID").login.password }}
    ```

[bitwarden]: https://bitwarden.com
[cli]: https://bitwarden.com/help/cli
````

## File: assets/chezmoi.io/docs/reference/templates/bitwarden-functions/bitwardenAttachment.md
````markdown
# `bitwardenAttachment` *filename* *itemid*

`bitwardenAttachment` returns a document from [Bitwarden][bitwarden] using the
[Bitwarden CLI][cli] (`bw`). *filename* and *itemid* are passed to `bw get
attachment $FILENAME --itemid $ITEMID` and the output is returned.

The output from `bw` is cached so calling `bitwardenAttachment` multiple times
with the same *filename* and *itemid* will only invoke `bw` once.

!!! example

    ```
    {{- bitwardenAttachment "$FILENAME" "$ITEMID" -}}
    ```

[bitwarden]: https://bitwarden.com/
[cli]: https://bitwarden.com/help/article/cli/
````

## File: assets/chezmoi.io/docs/reference/templates/bitwarden-functions/bitwardenAttachmentByRef.md
````markdown
# `bitwardenAttachmentByRef` *filename* *args*

`bitwardenAttachmentByRef` returns a document from [Bitwarden][bitwarden] using
the [Bitwarden CLI][cli] (`bw`). This method requires two calls to `bw` to
complete:

1. First, *args* are passed to `bw get` in order to retrieve the item's
   *itemid*.
2. Then, *filename* and *itemid* are passed to `bw get attachment $FILENAME
   --itemid $ITEMID` and the output from `bw` is returned.

The output from `bw` is cached so calling `bitwardenAttachmentByRef` multiple
times with the same *filename* and *itemid* will only invoke `bw` once.

!!! example

    ```
    {{- bitwardenAttachmentByRef "$FILENAME" "$ARGS" -}}
    ```

!!! example

    ```
    {{- bitwardenAttachmentByRef "id_rsa" "item" "example.com" -}}
    ```

[bitwarden]: https://bitwarden.com/
[cli]: https://bitwarden.com/help/article/cli/
````

## File: assets/chezmoi.io/docs/reference/templates/bitwarden-functions/bitwardenFields.md
````markdown
# `bitwardenFields` [*arg*...]

`bitwardenFields` returns structured data retrieved from [Bitwarden][bitwarden]
using the [Bitwarden CLI][cli] (`bw`). *arg*s are passed to `bw get` unchanged,
the output from `bw get` is parsed as JSON, and the elements of `fields` are
returned as a dict indexed by each field's `name`.

The output from `bw get` is cached so calling `bitwardenFields` multiple times
with the same arguments will only invoke `bw get` once.

!!! example

    ```
    {{ (bitwardenFields "item" "$ITEMID").token.value }}
    ```

!!! example

    Given the output from `bw get`:

    ```json
    {
        "object": "item",
        "id": "bf22e4b4-ae4a-4d1c-8c98-ac620004b628",
        "organizationId": null,
        "folderId": null,
        "type": 1,
        "name": "example.com",
        "notes": null,
        "favorite": false,
        "fields": [
            {
                "name": "hidden",
                "value": "hidden-value",
                "type": 1
            },
            {
                "name": "token",
                "value": "token-value",
                "type": 0
            }
        ],
        "login": {
            "username": "username-value",
            "password": "password-value",
            "totp": null,
            "passwordRevisionDate": null
        },
        "collectionIds": [],
        "revisionDate": "2020-10-28T00:21:02.690Z"
    }
    ```

    the return value if `bitwardenFields` will be the map:

    ```json
    {
        "hidden": {
            "name": "hidden",
            "type": 1,
            "value": "hidden-value"
        },
        "token": {
            "name": "token",
            "type": 0,
            "value": "token-value"
        }
    }
    ```

[bitwarden]: https://bitwarden.com
[cli]: https://bitwarden.com/help/cli
````

## File: assets/chezmoi.io/docs/reference/templates/bitwarden-functions/bitwardenSecrets.md
````markdown
# `bitwardenSecrets` *secret-id* [*access-token*]

`bitwardenSecrets` returns structured data from [Bitwarden][bitwarden] using the
[Bitwarden Secrets CLI][secrets] (`bws`). *secret-id* is passed to `bws secret
get` and the output from `bws secret get` is parsed as JSON and returned.

If the additional *access-token* argument is given, it is passed to `bws secret
get` with the `--access-token` flag.

The output from `bws secret get` is cached so calling `bitwardenSecrets`
multiple times with the same *secret-id* and *access-token* will only invoke
`bws secret get` once.

!!!

    ```
    {{ (bitwardenSecrets "be8e0ad8-d545-4017-a55a-b02f014d4158").value }}
    ```

[bitwarden]: https://bitwarden.com
[secrets]: https://bitwarden.com/help/secrets-manager-cli/
````

## File: assets/chezmoi.io/docs/reference/templates/bitwarden-functions/index.md
````markdown
# Bitwarden functions

The `bitwarden*` and `rbw*` functions return data from [Bitwarden][bitwarden]
using the [Bitwarden CLI][bw] (`bw`), [Bitwarden Secrets CLI][bws] (`bws`), and
[`rbw`][rbw] commands.

## Automatic Bitwarden CLI unlock

By default, you must have unlocked your Bitwarden CLI session with the command

```bash
export BW_SESSION="$(bw unlock --raw)"
```

before running chezmoi.

Optionally, you can tell chezmoi to automatically run `bw unlock --raw` and set
the `BW_SESSION` environment variable by setting the `bitwarden.unlock`
configuration variable.  Valid values are:

| Value    | Effect                                                                          |
| -------- | ------------------------------------------------------------------------------- |
| `false`  | Never run `bw unlock --raw` automatically.                                      |
| `true`   | Always run `bw unlock --raw` automatically.                                     |
| `"auto"` | Only run `bw unlock --raw` if the `BW_SESSION` environment variable is not set. |

Additionally, if chezmoi runs `bw unlock raw` automatically, then chezmoi will
also run `bw lock` before terminating.

[bitwarden]: https://bitwarden.com
[bw]: https://bitwarden.com/help/article/cli/
[bws]: https://bitwarden.com/help/secrets-manager-cli/
[rbw]: https://github.com/doy/rbw
````

## File: assets/chezmoi.io/docs/reference/templates/bitwarden-functions/rbw.md
````markdown
# `rbw` *name* [*arg*...]

`rbw` returns structured data retrieved from [Bitwarden][bitwarden] using
[`rbw`][rbw]. *name* is passed to `rbw get --raw`, along with any extra *arg*s,
and the output is parsed as JSON.

The output from `rbw get --raw` is cached so calling `rbw` multiple times with
the same arguments will only invoke `rbw` once.

!!! example

    ```
    username = {{ (rbw "test-entry").data.username }}
    password = {{ (rbw "test-entry" "--folder" "my-folder").data.password }}
    ```

[bitwarden]: https://bitwarden.com
[rbw]: https://github.com/doy/rbw
````

## File: assets/chezmoi.io/docs/reference/templates/bitwarden-functions/rbwFields.md
````markdown
# `rbwFields` *name* [*arg*...]

`rbw` returns structured data retrieved from [Bitwarden][bitwarden] using
[`rbw`][rbw]. *name* is passed to `rbw get --raw`, along with any extra *arg*s,
the output is parsed as JSON, and the elements of `fields` are returned as
a dict indexed by each field's `name`.

The output from `rbw get --raw` is cached so calling `rbwFields` multiple times with
the same arguments will only invoke `rbwFields` once.

!!! example

    ```
    {{ (rbwFields "item").name.value }}
    {{ (rbwFields "item" "--folder" "my-folder").name.value }}
    ```

[bitwarden]: https://bitwarden.com
[rbw]: https://github.com/doy/rbw
````

## File: assets/chezmoi.io/docs/reference/templates/dashlane-functions/dashlaneNote.md
````markdown
# `dashlaneNote` *filter*

`dashlaneNote` returns the content of a secure note from [Dashlane][dashlane]
using the [Dashlane CLI][cli] (`dcli`). *filter* is passed to `dcli note`, and
the output from `dcli note` is just read as a multi-line string.

The output from `dcli note` is cached so calling `dashlaneNote` multiple times
with the same *filter* will only invoke `dcli note` once.

!!! example

    ```
    {{ dashlaneNote "filter" }}
    ```

[dashlane]: https://dashlane.com
[cli]: https://github.com/Dashlane/dashlane-cli
````

## File: assets/chezmoi.io/docs/reference/templates/dashlane-functions/dashlanePassword.md
````markdown
# `dashlanePassword` *filter*

`dashlanePassword` returns structured data from [Dashlane][dashlane] using the
[Dashlane CLI][cli] (`dcli`). *filter* is passed to `dcli password --output
json`, and the output from `dcli password` is parsed as JSON.

The output from `dcli password` cached so calling `dashlanePassword` multiple
times with the same *filter* will only invoke `dcli password` once.

!!! example

    ```
    {{ (index (dashlanePassword "filter") 0).password }}
    ```

[dashlane]: https://dashlane.com
[cli]: https://github.com/Dashlane/dashlane-cli
````

## File: assets/chezmoi.io/docs/reference/templates/dashlane-functions/index.md
````markdown
# Dashlane functions

The `dashlane*` functions return data from [Dashlane][dashlane]
using the [Dashlane CLI][cli].

[dashlane]: https://dashlane.com
[cli]: https://github.com/Dashlane/dashlane-cli
````

## File: assets/chezmoi.io/docs/reference/templates/doppler-functions/doppler.md
````markdown
# `doppler` *key* [*project* [*config*]]

`doppler` returns the secret for the specified project and configuration from
[Doppler][doppler] using `doppler secrets download --json --no-file`.

If either of *project* or *config* are empty or
omitted, then chezmoi will use the value from the
`doppler.project` and
`doppler.config` config variables if they are set and not empty.

!!! example

    ```
    {{ doppler "SECRET_NAME" "project_name" "configuration_name" }}
    ```

[doppler]: https://www.doppler.com
````

## File: assets/chezmoi.io/docs/reference/templates/doppler-functions/dopplerProjectJson.md
````markdown
# `dopplerProjectJson` [*project* [*config*]]

`dopplerProjectJson` returns the secret for the specified project and
configuration from [Doppler][doppler] using `doppler secrets download --json
--no-file` as `json` structured data.

If either of *project* or *config* are empty or
omitted, then chezmoi will use the value from the
`doppler.project` and
`doppler.config` config variables if they are set and not empty.

!!! example

    ```
    {{ (dopplerProjectJson "project_name" "configuration_name").SECRET_NAME }}
    ```

[doppler]: https://www.doppler.com
````

## File: assets/chezmoi.io/docs/reference/templates/doppler-functions/index.md
````markdown
# Doppler

chezmoi includes support for [Doppler][doppler] using the `doppler` CLI to
expose data through the `doppler` and `dopplerProjectJson` template functions.

[doppler]: https://www.doppler.com
````

## File: assets/chezmoi.io/docs/reference/templates/ejson-functions/ejsonDecrypt.md
````markdown
# `ejsonDecrypt` *filePath*

`ejsonDecrypt` returns the decrypted content of an [ejson][ejson]-encrypted
file.

*filePath* indicates where the encrypted file is located.

The decrypted file is cached so calling `ejsonDecrypt` multiple times with the
same *filePath* will only run through the decryption process once. The cache is
shared with `ejsonDecryptWithKey`.

!!! example

    ```
    {{ (ejsonDecrypt "my-secrets.ejson").password }}
    ```

[ejson]: https://github.com/Shopify/ejson
````

## File: assets/chezmoi.io/docs/reference/templates/ejson-functions/ejsonDecryptWithKey.md
````markdown
# `ejsonDecryptWithKey` *filePath* *key*

`ejsonDecryptWithKey` returns the decrypted content of an
[ejson][ejson]-encrypted file.

*filePath* indicates where the encrypted file is located,
and *key* is used to decrypt the file.

The decrypted file is cached so calling `ejsonDecryptWithKey` multiple
times with the same *filePath* will only run through the decryption
process once. The cache is shared with `ejsonDecrypt`.

!!! example

    ```
    {{ (ejsonDecryptWithKey "my-secrets.ejson" "top-secret-key").password }}
    ```

[ejson]: https://github.com/Shopify/ejson
````

## File: assets/chezmoi.io/docs/reference/templates/ejson-functions/index.md
````markdown
# ejson functions

The `ejson*` functions return data from [ejson][ejson]-encrypted files.

[ejson]: https://github.com/Shopify/ejson
````

## File: assets/chezmoi.io/docs/reference/templates/functions/abortEmpty.md
````markdown
# `abortEmpty`

`abortEmpty` causes template execution to immediately stop and return the empty
string. If `abortEmpty` is called in a sub-template executed by
`includeTemplate` then all template execution stops and returns the empty
string, not just the sub-template.

!!! example

    ```
    {{ abortEmpty }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/comment.md
````markdown
# `comment` *prefix* *text*

`comment` returns *text* with each line prefixed with *prefix*.

`comment` is typically used to comment out blocks of multi-line text
unconditionally. In contrast, the [`ensureLinePrefix` template
function](ensureLinePrefix.md) can be used to only comment out lines that are
not already comments.

!!! example

    ```
    {{ "Line 1\nLine 2\n" | comment "# " }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/completion.md
````markdown
# `completion` *shell*

`completion` returns chezmoi's shell completion for *shell*. *shell* can be one
of `bash`, `fish`, `powershell`, or `zsh`.

!!! example

    ```
    {{ completion "zsh" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/decrypt.md
````markdown
# `decrypt` *ciphertext*

`decrypt` decrypts *ciphertext* using chezmoi's configured encryption method.

!!! example

    ```
    {{ joinPath .chezmoi.sourceDir ".ignored-encrypted-file.age" | include | decrypt }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/deleteValueAtPath.md
````markdown
# `deleteValueAtPath` *path* *dict*

`deleteValueAtPath` modifies *dict* to delete the value at *path* and returns
*dict*. *path* can be either a string containing a `.`-separated list of keys or
a list of keys.

If *path* does not exist in *dict* then `deleteValueAtPath` returns *dict*
unchanged.

!!! example

    ```
    {{ dict "outer" (dict "inner" "value") | deleteValueAtPath "outer.inner" | toJson }}
    {{ dict | setValueAtPath "key1" "value1" | setValueAtPath "key2.nestedKey" "value2" | toJson }}
    {{ dict | setValueAtPath (list "key2" "nestedKey") "value2" | toJson }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/encrypt.md
````markdown
# `encrypt` *plaintext*

`encrypt` encrypts *plaintext* using chezmoi's configured encryption method.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/ensureLinePrefix.md
````markdown
# `ensureLinePrefix` *prefix* [*prefix-to-add*] *text*

`ensureLinePrefix` ensures that each line of *text* starts with *prefix*. If any
line does not start with *prefix* then *prefix-to-add* is prepended to that
line.

Typically, `ensureLinePrefix` is used to ensure that lines are commented out,
similar to the [`comment` template function](comment.md). `ensureLinePrefix`
only modifies lines that are not already comments, whereas `comment` modifies
all lines, even if they are already comments.

!!! example

    ```
    {{ "### Heading\nBody\n" | ensureLinePrefix "#" }}
    {{ "### Heading\nBody\n" | ensureLinePrefix "#" "# " }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/eqFold.md
````markdown
# `eqFold` *string1* *string2* [*extraString*...]

`eqFold` returns the boolean truth of comparing *string1* with *string2* and
any number of *extraString*s under Unicode case-folding.

!!! example

    ```
    {{ $commandOutput := output "path/to/output-FOO.sh" }}
    {{ if eqFold "foo" $commandOutput }}
    # $commandOutput is "foo"/"Foo"/"FOO"...
    {{ else if eqFold "bar" $commandOutput }}
    # $commandOutput is "bar"/"Bar"/"BAR"...
    {{ end }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/exec.md
````markdown
# `exec` *name* [*arg*...]

`exec` executes the command *name* with *arg*s and returns `true` if the command
succeeded, `false` if it failed, or an error if the command cannot be found.
The command's output is ignored. The execution occurs every time that the
template is executed. It is the user's responsibility to ensure that executing
the command is both idempotent and fast.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/findExecutable.md
````markdown
# `findExecutable` *file* *path-list*

`findExecutable` searches for an executable named *file* in directories
identified by *path-list*. The result will be the executable file concatenated
with the matching path. If an executable *file* cannot be found in *path-list*,
`findExecutable` returns an empty string.

`findExecutable` is provided as an alternative to [`lookPath`][site-lookpath] so
that you can interrogate the system PATH as it would be configured after
`chezmoi apply`. Like `lookPath`, `findExecutable` is not hermetic: its return
value depends on the state of the file system at the moment the template is
executed. Exercise caution when using it in your templates.

The return value of the first successful call to `findExecutable` is cached, and
future calls to `findExecutable` with the same parameters will return this path.

!!! info

    On Windows, the resulting path will contain the first found executable
    extension as identified by the environment variable `%PathExt%`.

!!! example

    ```
    {{ if findExecutable "mise" (list "bin" "go/bin" ".cargo/bin" ".local/bin") }}
    # $HOME/.cargo/bin/mise exists and will probably be in $PATH after apply
    {{ end }}
    ```

[site-lookpath]: /reference/templates/functions/lookPath.md
````

## File: assets/chezmoi.io/docs/reference/templates/functions/findOneExecutable.md
````markdown
# `findOneExecutable` *file-list* *path-list*

`findOneExecutable` searches for an executable from *file-list* in directories
identified by *path-list*, finding the first matching executable in the first
matching directory (each directory is searched for matching executables in
turn). The result will be the executable file concatenated with the matching
path. If an executable from *file-list* cannot be found in *path-list*,
`findOneExecutable` returns an empty string.

`findOneExecutable` is provided as an alternative to [`lookPath`][lookpath]
so that you can interrogate the system PATH as it would be configured after
`chezmoi apply`. Like `lookPath`, `findOneExecutable` is not hermetic: its
return value depends on the state of the file system at the moment the template
is executed. Exercise caution when using it in your templates.

The return value of the first successful call to `findOneExecutable` is cached,
and future calls to `findOneExecutable` with the same parameters will return
this path.

!!! info

    On Windows, the resulting path will contain the first found executable
    extension as identified by the environment variable `%PathExt%`.

!!! example

    ```
    {{ if findOneExecutable (list "eza" "exa") (list "bin" "go/bin" ".cargo/bin" ".local/bin") }}
    # $HOME/.cargo/bin/exa exists and will probably be in $PATH after apply
    {{ end }}
    ```

[lookpath]: /reference/templates/functions/lookPath.md
````

## File: assets/chezmoi.io/docs/reference/templates/functions/fromIni.md
````markdown
# `fromIni` *initext*

`fromIni` returns the parsed value of *initext*.

!!! example

    ```
    {{ (fromIni "[section]\nkey = value").section.key }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/fromJson.md
````markdown
# `fromJson` *jsontext*

`fromJson` parses *jsontext* as JSON and returns the parsed value.

JSON numbers that can be represented exactly as 64-bit signed integers are
returned as such. Otherwise, if the number is in the range of 64-bit IEEE
floating point values, it is returned as such. Otherwise, the number is returned
as a string. See [RFC7159 Section 6][rfc7159s6].

[rfc7159S6]: https://www.rfc-editor.org/rfc/rfc7159#section-6
````

## File: assets/chezmoi.io/docs/reference/templates/functions/fromJsonc.md
````markdown
# `fromJsonc` *jsonctext*

`fromJsonc` parses *jsonctext* as JSONC using
[`github.com/tailscale/hujson`][hujson] and returns the parsed value.

[hujson]: https://github.com/tailscale/hujson
````

## File: assets/chezmoi.io/docs/reference/templates/functions/fromToml.md
````markdown
# `fromToml` *tomltext*

`fromToml` returns the parsed value of *tomltext*.

!!! example

    ```
    {{ (fromToml "[section]\nkey = \"value\"").section.key }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/fromYaml.md
````markdown
# `fromYaml` *yamltext*

`fromYaml` returns the parsed value of *yamltext*.

!!! example

    ```
    {{ (fromYaml "key1: value\nkey2: value").key2 }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/getRedirectedURL.md
````markdown
# `getRedirectedURL` *url*

`getRedirectedURL` returns the final URL after following any HTTP redirects
from the given *url*. If the *url* does not redirect, it returns the original
*url*.

`getRedirectedURL` is not hermetic: its return value depends on the state of
the network and the remote server at the moment the template is executed.
Exercise caution when using it in your templates.

!!! example

    ```
    {{ getRedirectedURL "https://github.com/twpayne/chezmoi/releases/latest" }}
    {{ getRedirectedURL "https://github.com/twpayne/chezmoi/raw/HEAD/README.md" }}
    {{ getRedirectedURL "https://git.io/chezmoi" }}
    ```

    This will return something like:

    ```
    https://github.com/twpayne/chezmoi/releases/tag/v2.62.7
    https://raw.githubusercontent.com/twpayne/chezmoi/aa57d1d773715e02103e87f78c58b99f9b91fc0c/README.md
    https://raw.githubusercontent.com/twpayne/chezmoi/master/assets/scripts/install.sh
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/glob.md
````markdown
# `glob` *pattern*

`glob` returns the list of files matching *pattern* according to
[`doublestar.Glob`][glob]. Relative paths are interpreted relative to the
destination directory.

[glob]: https://pkg.go.dev/github.com/bmatcuk/doublestar/v4#Glob
````

## File: assets/chezmoi.io/docs/reference/templates/functions/hexDecode.md
````markdown
# `hexDecode` *hextext*

`hexDecode` returns *hextext* decoded from a hex-encoding string.

!!! example

    ```
    {{ hexDecode "68656c6c6f" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/hexEncode.md
````markdown
# `hexEncode` *string*

`hexEncode` returns *string* encoded as a hex string.

!!! example

    ```
    {{ hexEncode "example" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/include.md
````markdown
# `include` *filename*

`include` returns the literal contents of the file named `*filename*`. Relative
paths are interpreted relative to the source directory.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/includeTemplate.md
````markdown
# `includeTemplate` *filename* [*data*]

`includeTemplate` returns the result of executing the contents of *filename*
with the optional *data*. Relative paths are first searched for in
`.chezmoitemplates` and, if not found, are interpreted relative to the source
directory.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/index.md
````markdown
# Functions

All standard [`text/template`][go-template] and [text template functions from
`sprig`][sprig] are included. chezmoi provides some additional functions.

[go-template]: https://pkg.go.dev/text/template
[sprig]: http://masterminds.github.io/sprig/
````

## File: assets/chezmoi.io/docs/reference/templates/functions/ioreg.md
````markdown
# `ioreg`

On macOS, `ioreg` returns the structured output of the `ioreg -a -l` command,
which includes detailed information about the I/O Kit registry.

On non-macOS operating systems, `ioreg` returns `nil`.

The output from `ioreg` is cached so multiple calls to the `ioreg` function
will only execute the `ioreg -a -l` command once.

!!! example

    ```
    {{ if eq .chezmoi.os "darwin" }}
    {{   $serialNumber := index ioreg "IORegistryEntryChildren" 0 "IOPlatformSerialNumber" }}
    {{ end }}
    ```

!!! warning

    The `ioreg` function can be very slow and should not be used. It will be
    removed in a later version of chezmoi.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/isExecutable.md
````markdown
# `isExecutable` *file*

`isExecutable` returns true if a file is executable.

!!! example

    ```
    {{ if isExecutable "/bin/echo" }}
    # echo is executable
    {{ end }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/joinPath.md
````markdown
# `joinPath` *element*...

`joinPath` joins any number of path elements into a single path, separating
them with the OS-specific path separator. Empty elements are ignored. The
result is cleaned. If the argument list is empty or all its elements are empty,
`joinPath` returns an empty string. On Windows, the result will only be a UNC
path if the first non-empty element is a UNC path.

!!! example

    ```text
    {{ joinPath .chezmoi.homeDir ".zshrc" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/jq.md
````markdown
# `jq` *query* *input*

`jq` runs the [jq][jq] query *query* against *input* and returns a list of
results.

!!! example

    ```
    {{ dict "key" "value" | jq ".key" | first }}
    ```

!!! warning

    `jq` uses [`github.com/itchyny/gojq`][gojq], which behaves slightly
    differently to the `jq` command in some [edge cases][cases].

[jq]: https://jqlang.org
[gojq]: https://github.com/itchyny/gojq
[cases]: https://github.com/itchyny/gojq#difference-to-jq
````

## File: assets/chezmoi.io/docs/reference/templates/functions/lookPath.md
````markdown
# `lookPath` *file*

`lookPath` searches for an executable named *file* in the directories named by
the `PATH` environment variable. If file contains a slash, it is tried directly
and the `PATH` is not consulted. The result may be an absolute path or a path
relative to the current directory. If *file* is not found, `lookPath` returns
an empty string.

`lookPath` is not hermetic: its return value depends on the state of the
environment and the file system at the moment the template is executed. Exercise
caution when using it in your templates.

The return value of the first successful call to `lookPath` is cached, and
future calls to `lookPath` for the same *file* will return this path.

!!! example

    ```
    {{ if lookPath "diff-so-fancy" }}
    # diff-so-fancy is in $PATH
    {{ end }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/lstat.md
````markdown
# `lstat` *name*

`lstat` runs [`os.Lstat`][lstat] on *name*. If *name* exists it returns
structured data. If *name* does not exist then it returns a false value. If
`os.Lstat` returns any other error then it raises an error. The structured value
returned if *name* exists contains the fields `name`, `size`, `mode`, `perm`,
`modTime`, `isDir`, and `type`.

`lstat` is not hermetic: its return value depends on the state of the file
system at the moment the template is executed. Exercise caution when using it in
your templates.

!!! example

    ```
    {{ if eq (joinPath .chezmoi.homeDir ".xinitrc" | lstat).type "symlink" }}
    # ~/.xinitrc exists and is a symlink
    {{ end }}
    ```

[lstat]: https://pkg.go.dev/os#File.Lstat
````

## File: assets/chezmoi.io/docs/reference/templates/functions/mozillaInstallHash.md
````markdown
# `mozillaInstallHash` *path*

`mozillaInstallHash` returns the Mozilla install hash for *path*. This is a
convenience function to assist the management of Firefox profiles.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/output.md
````markdown
# `output` *name* [*arg*...]

`output` returns the output of executing the command *name* with *arg*s. If
executing the command returns an error then template execution exits with an
error. The execution occurs every time that the template is executed. It is the
user's responsibility to ensure that executing the command is both idempotent
and fast.

!!! example

    ```
    current-context: {{ output "kubectl" "config" "current-context" | trim }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/outputList.md
````markdown
# `outputList` *name* [*argList*]

`outputList` returns the output of executing the command *name* with the
*argList*. If executing the command returns an error then template execution
exits with an error. The execution occurs every time that the template is
executed. It is the user's responsibility to ensure that executing the command
is both idempotent and fast.

This differs from [`output`][output] in that it allows for the *argsList* to be
created programmatically.

!!! example

    ```
    {{- $args := (list "config" "current-context")  }}
    current-context: {{ outputList "kubectl" $args | trim }}
    ```

[output]: /reference/templates/functions/output.md
````

## File: assets/chezmoi.io/docs/reference/templates/functions/pruneEmptyDicts.md
````markdown
# `pruneEmptyDicts` *dict*

`pruneEmptyDicts` modifies *dict* to remove nested empty dicts. Properties are
pruned from the bottom up, so any nested dicts that themselves only contain
empty dicts are pruned.

!!! example

    ```
    {{ dict "key" "value" "inner" (dict) | pruneEmptyDicts | toJson }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/quoteList.md
````markdown
# `quoteList` *list*

`quoteList` returns a list where each element is the corresponding element in
*list* quoted.

!!! example

    ```
    {{ $args := list "alpha" "beta" "gamma" }}
    command {{ $args | quoteList }}
    ```

    ```
    [section]
        array = [{{- $list | quoteList | join ", " -}}]
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/replaceAllRegex.md
````markdown
# `replaceAllRegex` *expr* *repl* *text*

`replaceAllRegex` returns *text* with all substrings matching the regular
expression *expr* replaced with *repl*. It is an alternative to [sprig's
`regexpReplaceAll` function][sprig] with a different argument order that
supports pipelining.

!!! example

    ```
    {{ "foo subject string" | replaceAllRegex "foo" "bar" }}
    ```

[sprig]: http://masterminds.github.io/sprig/strings.html
````

## File: assets/chezmoi.io/docs/reference/templates/functions/setValueAtPath.md
````markdown
# `setValueAtPath` *path* *value* *dict*

`setValueAtPath` modifies *dict* to set the value at *path* to *value* and
returns *dict*. *path* can be either a string containing a `.`-separated list of
keys or a list of keys. The function will create new key/value pairs in *dict*
if needed.

This is an alternative to [sprig's `set` function][dict] with a different
argument order that supports pipelining.

!!! example

    ```
    {{ dict | setValueAtPath "key1" "value1" | setValueAtPath "key2.nestedKey" "value2" | toJson }}
    {{ dict | setValueAtPath (list "key2" "nestedKey") "value2" | toJson }}
    ```

[dict]: http://masterminds.github.io/sprig/dicts.html
````

## File: assets/chezmoi.io/docs/reference/templates/functions/stat.md
````markdown
# `stat` *name*

`stat` runs [`os.Stat`][stat] on *name*. If *name* exists it returns structured
data. If *name* does not exist then it returns a false value. If `os.Stat`
returns any other error then it raises an error. The structured value returned
if *name* exists contains the fields `name`, `size`, `mode`, `perm`, `modTime`,
    `isDir`, and `type`.

`stat` is not hermetic: its return value depends on the state of the file system
at the moment the template is executed. Exercise caution when using it in your
templates.

!!! example

    ```
    {{ if stat (joinPath .chezmoi.homeDir ".pyenv") }}
    # ~/.pyenv exists
    {{ end }}
    ```

[stat]: https://pkg.go.dev/os#File.Stat
````

## File: assets/chezmoi.io/docs/reference/templates/functions/toIni.md
````markdown
# `toIni` *value*

`toIni` returns the ini representation of *value*, which must be a dict.

!!! example

    ```
    {{ dict "key" "value" "section" (dict "subkey" "subvalue") | toIni }}
    ```

!!! warning

    The ini format is not well defined, and the particular variant generated
    by `toIni` might not be suitable for you.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/toPrettyJson.md
````markdown
# `toPrettyJson` [*indent*] *value*

`toPrettyJson` returns the JSON representation of *value*. The optional *indent*
specifies how much nested elements are indented relative to their parent.
*indent* defaults to two spaces.

!!! examples

    ```
    {{ dict "a" (dict "b" "c") | toPrettyJson "\t" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/toString.md
````markdown
# `toString` *value*

`toString` returns the string representation of *value*. Notably, if *value* is
a pointer, then it is safely dereferenced. If *value* is a nil pointer, then
`toString` returns the string representation of the zero value of the pointee's
type.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/toStrings.md
````markdown
# `toStrings` [*value*...]

`toStrings` converts each argument to a string and returns the list of strings.
````

## File: assets/chezmoi.io/docs/reference/templates/functions/toToml.md
````markdown
# `toToml` *value*

`toToml` returns the TOML representation of *value*.

!!! example

    ```
    {{ dict "key" "value" | toToml }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/toYaml.md
````markdown
# `toYaml` *value*

`toYaml` returns the YAML representation of *value*.

!!! example

    ```
    {{ dict "key" "value" | toYaml }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/functions/warnf.md
````markdown
# `warnf` *format* [*arg*...]

`warnf` prints a message to stderr prefixed by `chezmoi: warning:` and returns
the empty string. *format* is interpreted as a [printf-style format string][fmt]
with the given *arg*s.

[fmt]: https://pkg.go.dev/fmt#hdr-Printing
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/gitHubKeys.md
````markdown
# `gitHubKeys` *user*

`gitHubKeys` returns *user*'s public SSH keys from GitHub using the GitHub API.
The returned value is a slice of structs with `.ID` and `.Key` fields.

!!! warning

    If you use this function to populate your `~/.ssh/authorized_keys` file
    then you potentially open SSH access to anyone who is able to modify or add
    to your GitHub public SSH keys, possibly including certain GitHub
    employees. You should not use this function on publicly-accessible machines
    and should always verify that no unwanted keys have been added, for example
    by using the `-v` / `--verbose` option when running `chezmoi apply` or
    `chezmoi update`.

    Additionally, GitHub automatically [removes keys which haven't been used in
    the last year][timeout]. This may cause your keys to be removed from
    `~/.ssh/authorized_keys` suddenly, and without any warning or indication of
    the removal. You should provide one or more keys in plain text alongside
    this function to avoid unknowingly losing remote access to your machine.

!!! example

    ```
    {{ range gitHubKeys "user" }}
    {{- .Key }}
    {{ end }}
    ```

[timeout]: https://docs.github.com/en/authentication/troubleshooting-ssh/deleted-or-missing-ssh-keys
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/gitHubLatestRelease.md
````markdown
# `gitHubLatestRelease` *owner-repo*

`gitHubLatestRelease` calls the GitHub API to retrieve the latest release about
the given *owner-repo*, returning structured data as defined by the
[GitHub Go API bindings][bindings].

Calls to `gitHubLatestRelease` are cached so calling `gitHubLatestRelease` with
the same *owner-repo* will only result in one call to the GitHub API.

!!! example

    ```
    {{ (gitHubLatestRelease "docker/compose").TagName }}
    ```

!!! hint

    Some fields in the returned object have type `*string`. Use the
    [`toString` template function][toString] to convert these to strings.

[bindings]: https://pkg.go.dev/github.com/google/go-github/v61/github#RepositoryRelease
[toString]: ../functions/toString.md
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/gitHubLatestReleaseAssetURL.md
````markdown
# `gitHubLatestReleaseAssetURL` *owner-repo* *pattern*

`gitHubLatestReleaseAssetURL` calls the GitHub API to retrieve the latest
release about the given *owner-repo*, returning structured data as defined by
the [GitHub Go API bindings][bindings]. It then iterates through all the
release's assets, returning the first one that matches *pattern*. *pattern* is
a shell pattern as [described in `path.Match`][match].

Calls to `gitHubLatestReleaseAssetURL` are cached so calling
`gitHubLatestReleaseAssetURL` with the same *owner-repo* will only result in one
call to the GitHub API.

!!! example

    ```
    {{ gitHubLatestReleaseAssetURL "FiloSottile/age" (printf "age-*-%s-%s.tar.gz" .chezmoi.os .chezmoi.arch) }}
    {{ gitHubLatestReleaseAssetURL "twpayne/chezmoi" (printf "chezmoi-%s-%s" .chezmoi.os .chezmoi.arch) }}

    ```
!!! hint

    Some fields in the returned object have type `*string`. Use the
    [`toString` template function][toString] to convert these to strings.

[bindings]: https://pkg.go.dev/github.com/google/go-github/v61/github#RepositoryRelease
[match]: https://pkg.go.dev/path#Match
[toString]: ../functions/toString.md
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/gitHubLatestTag.md
````markdown
# `gitHubLatestTag` *owner-repo*

`gitHubLatestTag` calls the GitHub API to retrieve the latest tag for the given
*owner-repo*, returning structured data as defined by the [GitHub Go API
bindings][bindings].

Calls to `gitHubLatestTag` are cached the same as [`githubTags`][tags],
so calling `gitHubLatestTag` with the same *owner-repo* will only result in one
call to the GitHub API.

!!! example

    ```
    {{ (gitHubLatestTag "docker/compose").Name }}
    ```

!!! warning

    `gitHubLatestTag` returns the first tag returned by the [list repository
    tags GitHub API endpoint][endpoint]. Although this seems to be the most
    recent tag, the GitHub API documentation does not specify the order of the
    returned tags.

!!! hint

    Some fields in the returned object have type `*string`. Use the
    [`toString` template function][toString] to convert these to strings.

[bindings]: https://pkg.go.dev/github.com/google/go-github/v61/github#RepositoryTag
[endpoint]: https://docs.github.com/en/rest/repos/repos#list-repository-tags
[tags]: /reference/templates/github-functions/gitHubTags.md
[toString]: ../functions/toString.md
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/gitHubRelease.md
````markdown
# `gitHubRelease` *owner-repo* *version*

`gitHubRelease` calls the GitHub API to retrieve the latest releases about
the given *owner-repo*, It iterates through all the versions of the release,
fetching the first entry equal to *version*.

It then returns structured data as defined by the [GitHub Go API bindings][bindings].

Calls to `gitHubRelease` are cached so calling `gitHubRelease` with
the same *owner-repo* *version* will only result in one call to the GitHub API.

!!! example

    ```
    {{ (gitHubRelease "docker/compose" "v2.29.1").TagName }}
    ```

!!! hint

    Some fields in the returned object have type `*string`. Use the
    [`toString` template function][toString] to convert these to strings.

[bindings]: https://pkg.go.dev/github.com/google/go-github/v61/github#RepositoryRelease
[toString]: ../functions/toString.md
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/gitHubReleaseAssetURL.md
````markdown
# `gitHubReleaseAssetURL` *owner-repo* *version* *pattern*

`gitHubReleaseAssetURL` calls the GitHub API to retrieve the latest
releases about the given *owner-repo*, returning structured data as defined by
the [GitHub Go API bindings][bindings]. It iterates through all the versions of
the release, returning the first entry equal to *version*. It then iterates
through all the release's assets, returning the first one that matches
*pattern*. *pattern* is a shell pattern as [described in `path.Match`][match].

Calls to `gitHubReleaseAssetURL` are cached so calling
`gitHubReleaseAssetURL` with the same *owner-repo* will only result in one
call to the GitHub API.

!!! example

    ```
    {{ gitHubReleaseAssetURL "FiloSottile/age" "age v1.2.0" (printf "age-*-%s-%s.tar.gz" .chezmoi.os .chezmoi.arch) }}
    {{ gitHubReleaseAssetURL "twpayne/chezmoi" "v2.50.0" (printf "chezmoi-%s-%s" .chezmoi.os .chezmoi.arch) }}
    ```

[bindings]: https://pkg.go.dev/github.com/google/go-github/v61/github#RepositoryRelease
[match]: https://pkg.go.dev/path#Match
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/gitHubReleases.md
````markdown
# `gitHubReleases` *owner-repo*

`gitHubReleases` calls the GitHub API to retrieve the first page of releases for
the given *owner-repo*, returning structured data as defined by the
[GitHub Go API bindings][github-go].

Calls to `gitHubReleases` are cached so calling `gitHubReleases` with the same
*owner-repo* will only result in one call to the GitHub API.

!!! example

    ```
    {{ (index (gitHubReleases "docker/compose") 0).TagName }}
    ```

!!! note

    The maximum number of items returned by `gitHubReleases` is determined by
    default page size for the GitHub API.

!!! warning

    The values returned by `gitHubReleases` are not directly queryable via the
    [`jq`][jq] function and must instead be converted through JSON:

    ```
    {{ gitHubReleases "docker/compose" | toJson | fromJson | jq ".[0].tag_name" }}
    ```

!!! hint

    Some fields in the returned object have type `*string`. Use the
    [`toString` template function][toString] to convert these to strings.

[github-go]: https://pkg.go.dev/github.com/google/go-github/v61/github#RepositoryRelease
[jq]: /reference/templates/functions/jq.md
[toString]: ../functions/toString.md
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/gitHubTags.md
````markdown
# `gitHubTags` *owner-repo*

`gitHubTags` calls the GitHub API to retrieve the first page of tags for the
given *owner-repo*, returning structured data as defined by the
[GitHub Go API bindings][github-go].

Calls to `gitHubTags` are cached so calling `gitHubTags` with the same
*owner-repo* will only result in one call to the GitHub API.

!!! example

    ```
    {{ (index (gitHubTags "docker/compose") 0).Name }}
    ```

!!! note

    The maximum number of items returned by `gitHubReleases` is determined by
    default page size for the GitHub API.

!!! warning

    The values returned by `gitHubTags` are not directly queryable via the
    [`jq`][jq] function and must instead be converted through JSON:

    ```
    {{ gitHubTags "docker/compose" | toJson | fromJson | jq ".[0].name" }}
    ```

!!! hint

    Some fields in the returned object have type `*string`. Use the
    [`toString` template function][toString] to convert these to strings.

[github-go]: https://pkg.go.dev/github.com/google/go-github/v61/github#RepositoryTag
[jq]: /reference/templates/functions/jq.md
[toString]: ../functions/toString.md
````

## File: assets/chezmoi.io/docs/reference/templates/github-functions/index.md
````markdown
# GitHub functions

The `gitHub*` template functions return data from the GitHub API.

By default, chezmoi makes anonymous GitHub API requests, which are subject to
[GitHub's rate limits][limits] (currently 60 requests per hour per source IP
address). chezmoi caches results from identical GitHub API requests for the
period defined in `gitHub.refreshPeriod` (default one minute).

If any of the environment variables `$CHEZMOI_GITHUB_ACCESS_TOKEN`,
`$GITHUB_ACCESS_TOKEN`, or `$GITHUB_TOKEN` are found, then the first one found
will be used to authenticate the GitHub API requests which have a higher rate
limit (currently 5,000 requests per hour per user).

In practice, GitHub API rate limits are high enough chezmoi's caching of results
mean that you should rarely need to set a token, unless you are sharing a source
IP address with many other GitHub users. If needed, the GitHub documentation
describes how to [create a personal access token][pat].

[limits]: https://docs.github.com/en/rest/overview/resources-in-the-rest-api#rate-limiting
[pat]: https://docs.github.com/en/github/authenticating-to-github/creating-a-personal-access-token
````

## File: assets/chezmoi.io/docs/reference/templates/gopass-functions/gopass.md
````markdown
# `gopass` *gopass-name*

`gopass` returns passwords stored in [gopass][gopass] using the gopass CLI
(`gopass`). *gopass-name* is passed to `gopass show --password $GOPASS_NAME` and
the first line of the output of `gopass` is returned with the trailing newline
stripped. The output from `gopass` is cached so calling `gopass` multiple times
with the same *gopass-name* will only invoke `gopass` once.

!!! example

    ```
    {{ gopass "$PASS_NAME" }}
    ```

[gopass]: https://www.gopass.pw/
````

## File: assets/chezmoi.io/docs/reference/templates/gopass-functions/gopassRaw.md
````markdown
# `gopassRaw` *gopass-name*

`gopass` returns raw passwords stored in [gopass][gopass] using the gopass CLI
(`gopass`). *gopass-name* is passed to `gopass show --noparsing $GOPASS_NAME`
and the output is returned. The output from `gopassRaw` is cached so calling
`gopassRaw` multiple times with the same *gopass-name* will only invoke `gopass`
once.

[gopass]: https://www.gopass.pw/
````

## File: assets/chezmoi.io/docs/reference/templates/gopass-functions/index.md
````markdown
# gopass functions

The `gopass*` template functions return data stored in [gopass][gopass] using
the gopass CLI (`gopass`) or builtin code.

By default, chezmoi will use the gopass CLI (`gopass`). Depending on your gopass
configuration, you may have to enter your passphrase once for each secret.

When setting `gopass.mode` to `builtin`, chezmoi use builtin code to access the
goapass database and caches your passphrase in plaintext in memory until chezmoi
terminates.

!!! warning

    Using the builtin code is experimental and may be removed.

[gopass]: https://www.gopass.pw/
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/exit.md
````markdown
# `exit` *code*

`exit` stops template execution and causes chezmoi to exit with *code*.
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/index.md
````markdown
# Init functions

These template functions are only available when generating a config file with
`chezmoi init`. For testing with `chezmoi execute-template`, pass the `--init`
flag to enable them.
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptBool.md
````markdown
# `promptBool` *prompt* [*default*]

`promptBool` prompts the user with *prompt* and returns the user's response
interpreted as a boolean. If *default* is passed and the user's response is
empty then it returns *default*. The user's response is interpreted as follows
(case insensitive):

| Response                | Result  |
| ----------------------- | ------- |
| 1, on, t, true, y, yes  | `true`  |
| 0, off, f, false, n, no | `false` |
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptBoolOnce.md
````markdown
# `promptBoolOnce` *map* *path* *prompt* [*default*]

`promptBoolOnce` returns the value of *map* at *path* if it exists and is a
boolean value, otherwise it prompts the user for a boolean value with *prompt*
and an optional *default* using `promptBool`.

!!! example

    ```
    {{ $hasGUI := promptBoolOnce . "hasGUI" "Does this machine have a GUI" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptChoice.md
````markdown
# `promptChoice` *prompt* *choices* [*default*]

`promptChoice` prompts the user with *prompt* and *choices* and returns the user's response. *choices* must be a list of strings. If *default* is passed and the user's response is empty then it returns *default*.

!!! example

    ```
    {{- $choices := list "desktop" "server" -}}
    {{- $hosttype := promptChoice "What type of host are you on" $choices -}}
    [data]
        hosttype = {{- $hosttype | quote -}}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptChoiceOnce.md
````markdown
# `promptChoiceOnce` *map* *path* *prompt* *choices* [*default*]

`promptChoiceOnce` returns the value of *map* at *path* if it exists and is a
string, otherwise it prompts the user for one of *choices* with *prompt* and an
optional *default* using [`promptChoice`][pc].

!!! example

    ```
    {{- $choices := list "desktop" "laptop" "server" "termux" -}}
    {{- $hosttype := promptChoiceOnce . "hosttype" "What type of host are you on" $choices -}}
    [data]
        hosttype = {{- $hosttype | quote -}}
    ```

[pc]: /reference/templates/init-functions/promptChoice.md
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptInt.md
````markdown
# `promptInt` *prompt* [*default*]

`promptInt` prompts the user with *prompt* and returns the user's response
interpreted as an integer. If *default* is passed and the user's response is
empty then it returns *default*.
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptIntOnce.md
````markdown
# `promptIntOnce` *map* *path* *prompt* [*default*]

`promptIntOnce` returns the value of *map* at *path* if it exists and is an
integer value, otherwise it prompts the user for a integer value with *prompt*
and an optional *default* using `promptInt`.

!!! example

    ```
    {{ $monitors := promptIntOnce . "monitors" "How many monitors does this machine have" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptMultichoice.md
````markdown
# `promptMultichoice` *prompt* *choices* [*default*]

`promptMultichoice` prompts the user with *prompt* and *choices* and returns the
user's response. *choices* must be a list of strings. If a *default* list is
passed and the user's response is empty then it returns *default*.

!!! example

    ```
    {{- $choices := list "chocolate" "strawberry" "vanilla" "pistachio" -}}
    {{- $icecream := promptMultichoice "What type of ice cream do you like"
        $choices (list "pistachio" "chocolate")
    -}}
    [data]
        icecream = {{- $icecream | toToml -}}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptMultichoiceOnce.md
````markdown
# `promptMultichoiceOnce` *map* *path* *prompt* *choices* [*default*]

`promptMultichoiceOnce` returns the value of *map* at *path* if it exists and is
a string, otherwise it prompts the user for one of *choices* with *prompt* and
an optional list *default* using [`promptMultichoice`][pm].

!!! example

    ```
    {{- $choices := list "chocolate" "strawberry" "vanilla" "pistachio" -}}
    {{- $icecream := promptMultichoiceOnce
        . "icecream"
        "What type of ice cream do you like"
        $choices
        (list "pistachio" "chocolate")
    -}}
    [data]
        icecream = {{- $icecream | toToml -}}
    ```

[pm]: /reference/templates/init-functions/promptMultichoice.md
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptString.md
````markdown
# `promptString` *prompt* [*default*]

`promptString` prompts the user with *prompt* and returns the user's response
with all leading and trailing spaces stripped. If *default* is passed and the
user's response is empty then it returns *default*.

!!! example

    ```
    {{ $email := promptString "email" -}}
    [data]
        email = {{ $email | quote }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/promptStringOnce.md
````markdown
# `promptStringOnce` *map* *path* *prompt* [*default*]

`promptStringOnce` returns the value of *map* at *path* if it exists and is a
string value, otherwise it prompts the user for a string value with *prompt* and
an optional *default* using `promptString`.

!!! example

    ```
    {{ $email := promptStringOnce . "email" "What is your email address" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/stdinIsATTY.md
````markdown
# `stdinIsATTY`

`stdinIsATTY` returns `true` if chezmoi's standard input is a TTY. It is
primarily useful for determining whether `prompt*` functions should be called
or default values be used.

!!! example

    ```
    {{ $email := "" }}
    {{ if stdinIsATTY }}
    {{   $email = promptString "email" }}
    {{ else }}
    {{   $email = "user@example.com" }}
    {{ end }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/init-functions/writeToStdout.md
````markdown
# `writeToStdout` *string*...

`writeToStdout` writes each *string* to stdout.

!!! example

    ```text
    {{- writeToStdout "Hello, world\n" -}}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/keepassxc-functions/index.md
````markdown
# KeePassXC functions

The `keepassxc*` template functions return structured data retrieved from
a [KeePassXC][keepassxc] database using the KeePassXC CLI (`keepassxc-cli`)

The database is configured by setting `keepassxc.database` in the configuration
file. You will be prompted for the database password the first time
`keepassxc-cli` is run, and the password is cached, in plain text, in memory
until chezmoi terminates.

The command used can be changed by setting the `keepassxc.command` configuration
variable, and extra arguments can be added by setting `keepassxc.args`. The
password prompt can be disabled by setting `keepassxc.prompt` to `false`.

By default, chezmoi will prompt for the KeePassXC password when required and
cache it for the duration of chezmoi's execution. Setting `keepassxc.mode` to
`open` will tell chezmoi to instead open KeePassXC's console with `keepassxc-cli
open` followed by `keepassxc.args`. chezmoi will use this console to request
values from KeePassXC.

When setting `keepassxc.mode` to `builtin`, chezmoi uses a builtin library to
access a keepassxc database, which can be handy if `keepassxc-cli` is not
available. Some KeePassXC features (such as Yubikey-enhanced encryption) may not
be available with builtin support.

[keepassxc]: https://keepassxc.org/
````

## File: assets/chezmoi.io/docs/reference/templates/keepassxc-functions/keepassxc.md
````markdown
# `keepassxc` *entry*

`keepassxc` returns structured data for *entry* using `keepassxc-cli`.

The output from `keepassxc-cli` is parsed into key-value pairs and cached so
calling `keepassxc` multiple times with the same *entry* will only invoke
`keepassxc-cli` once.

!!! example

    ```
    username = {{ (keepassxc "example.com").UserName }}
    password = {{ (keepassxc "example.com").Password }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/keepassxc-functions/keepassxcAttachment.md
````markdown
# `keepassxcAttachment` *entry* *name*

`keepassxcAttachment` returns the attachment with *name* of *entry* using
`keepassxc-cli`.

!!! info

    `keepassxcAttachment` requires `keepassxc-cli` version 2.7.0 or later.

!!! example

    ```
    {{- keepassxcAttachment "SSH Config" "config" -}}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/keepassxc-functions/keepassxcAttribute.md
````markdown
# `keepassxcAttribute` *entry* *attribute*

`keepassxcAttribute` returns the attribute *attribute* of *entry* using
`keepassxc-cli`, with any leading or trailing whitespace removed.

!!! example

    ```
    {{ keepassxcAttribute "SSH Key" "private-key" }}
    ```
````

## File: assets/chezmoi.io/docs/reference/templates/keeper-functions/index.md
````markdown
# Keeper functions

The `keeper*` functions return data from [Keeper][keeper] [Commander CLI][cli]
(`keeper`).

The command used can by changed by setting the `keeper.command` configuration
variable, and extra arguments can be added by setting `keeper.args`.

[keeper]: https://www.keepersecurity.com/
[cli]: https://docs.keeper.io/secrets-manager/commander-cli
````

## File: assets/chezmoi.io/docs/reference/templates/keeper-functions/keeper.md
````markdown
# `keeper` *uid*

`keeper` returns structured data retrieved from [Keeper][keeper] using the
[Commander CLI][cli]. *uid* is passed to `keeper get --format=json` and the
output is parsed as JSON.

[keeper]: https://www.keepersecurity.com/
[cli]: https://docs.keeper.io/secrets-manager/commander-cli
````

## File: assets/chezmoi.io/docs/reference/templates/keeper-functions/keeperDataFields.md
````markdown
# `keeperDataFields` *uid*

`keeperDataFields` returns the `.data.fields` elements of `keeper get
--format=json *uid*` indexed by `type`.

## Examples

```text
url = {{ (keeperDataFields "$UID").url }}
login = {{ index (keeperDataFields "$UID").login 0 }}
password = {{ index (keeperDataFields "$UID").password 0 }}
```
````

## File: assets/chezmoi.io/docs/reference/templates/keeper-functions/keeperFindPassword.md
````markdown
# `keeperFindPassword` *query*

`keeperFindPassword` returns the output of `keeper find-password query`. *query*
can be a UID or a path.
````

## File: assets/chezmoi.io/docs/reference/templates/keyring-functions/keyring.md
````markdown
# `keyring` *service* *user*

`keyring` retrieves the value associated with *service* and *user* from the
user's keyring.

| OS      | Keyring                     |
| ------- | --------------------------- |
| macOS   | Keychain                    |
| Linux   | GNOME Keyring               |
| Windows | Windows Credentials Manager |
| FreeBSD | GNOME Keyring               |

!!! example

    ```
    [github]
        user = {{ .github.user | quote }}
        token = {{ keyring "github" .github.user | quote }}
    ```

!!! warning

    On FreeBSD, the `keyring` template function is only available if chezmoi
    was compiled with cgo enabled. The official release binaries of chezmoi are
    **not** compiled with cgo enabled, and `keyring` will always return an
    empty string.
````

## File: assets/chezmoi.io/docs/reference/templates/lastpass-functions/index.md
````markdown
# LastPass functions

The `lastpass*` template functions return structured data from
[LastPass][lastpass] using the [LastPass CLI][cli] (`lpass`).

[lastpass]: https://lastpass.com/
[cli]: https://lastpass.github.io/lastpass-cli/lpass.1.html
````

## File: assets/chezmoi.io/docs/reference/templates/lastpass-functions/lastpass.md
````markdown
# `lastpass` *id*

`lastpass` returns structured data from [LastPass][lastpass] using the [LastPass
CLI][cli] (`lpass`). *id* is passed to `lpass show --json $ID` and the output
from `lpass` is parsed as JSON. In addition, the `note` field, if present, is
further parsed as colon-separated key-value pairs. The structured data is an
array so typically the `index` function is used to extract the first item. The
output from `lastpass` is cached so calling `lastpass` multiple times with the
same *id* will only invoke `lpass` once.

!!! example

    ```
    githubPassword = {{ (index (lastpass "GitHub") 0).password | quote }}
    {{ (index (lastpass "SSH") 0).note.privateKey }}
    ```

[lastpass]: https://lastpass.com/
[cli]: https://lastpass.github.io/lastpass-cli/lpass.1.html
````

## File: assets/chezmoi.io/docs/reference/templates/lastpass-functions/lastpassRaw.md
````markdown
# `lastpassRaw` *id*

`lastpassRaw` returns structured data from [LastPass][lastpass] using the
[LastPass CLI][cli] (`lpass`). It behaves identically to the `lastpass`
function, except that no further parsing is done on the `note` field.

!!! example

    ```
    {{ (index (lastpassRaw "SSH Private Key") 0).note }}
    ```

[lastpass]: https://lastpass.com/
[cli]: https://lastpass.github.io/lastpass-cli/lpass.1.html
````

## File: assets/chezmoi.io/docs/reference/templates/pass-functions/index.md
````markdown
# pass functions

The `pass` template functions return passwords stored in [pass][pass] using the
pass CLI (`pass`).

!!! hint

    To use a pass-compatible password manager like [passage][passage], set
    `pass.command` to the name of the binary and use chezmoi's `pass*` template
    functions as if you were using pass.

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    [pass]
        command = "passage"
    ```

[pass]: https://www.passwordstore.org/
[passage]: https://github.com/FiloSottile/passage,
````

## File: assets/chezmoi.io/docs/reference/templates/pass-functions/pass.md
````markdown
# `pass` *pass-name*

`pass` returns passwords stored in [pass][pass] using the pass CLI (`pass`).
*pass-name* is passed to `pass show $PASS_NAME` and the first line of the output
of `pass` is returned with the trailing newline stripped. The output from `pass`
is cached so calling `pass` multiple times with the same *pass-name* will only
invoke `pass` once.

!!! example

    ```
    {{ pass "$PASS_NAME" }}
    ```

[pass]: https://www.passwordstore.org/
````

## File: assets/chezmoi.io/docs/reference/templates/pass-functions/passFields.md
````markdown
# `passFields` *pass-name*

`passFields` returns structured data stored in [pass][pass] using the pass CLI
(`pass`). *pass-name* is passed to `pass show $PASS_NAME` and the output is
parsed as colon-separated key-value pairs, one per line. The return value is
a map of keys to values.

!!! example

    Given the output from `pass`:

    ```
    GitHub
    login: username
    password: secret
    ```

    the return value will be the map:

    ```json
    {
        "login": "username",
        "password": "secret"
    }
    ```

!!! example

    ```
    {{ (passFields "GitHub").password }}
    ```

[pass]: https://www.passwordstore.org
````

## File: assets/chezmoi.io/docs/reference/templates/pass-functions/passRaw.md
````markdown
# `passRaw` *pass-name*

`passRaw` returns passwords stored in [pass][pass] using the pass CLI (`pass`).
*pass-name* is passed to `pass show $PASS_NAME` and the output is returned. The
output from `pass` is cached so calling `passRaw` multiple times with the same
*pass-name* will only invoke `pass` once.

[pass]: https://www.passwordstore.org/
````

## File: assets/chezmoi.io/docs/reference/templates/passhole-functions/index.md
````markdown
# Passhole

chezmoi includes support for [KeePass][keepass] using the [Passhole CLI][cli]
(`ph`).

[keepass]: https://keepass.info/
[cli]: https://github.com/Evidlo/passhole
````

## File: assets/chezmoi.io/docs/reference/templates/passhole-functions/passhole.md
````markdown
# passhole *path* *field*

`passhole` returns the *field* of *path* from a [KeePass][keepass] database
using [passhole][passhole]'s `ph` command.

!!! example

    ```
    {{ passhole "example.com" "password" }}
    ```

[keepass]: https://keepass.info/
[passhole]: https://github.com/Evidlo/passhole
````

## File: assets/chezmoi.io/docs/reference/templates/protonpass-functions/index.md
````markdown
# Proton Pass

The `protonPass*` template functions return structured data from [Proton
Pass][protonpass] using the [Proton Pass CLI][protonpass-cli] (`pass-cli`).

[protonpass]: https://proton.me/pass
[protonpass-cli]: https://protonpass.github.io/pass-cli/
````

## File: assets/chezmoi.io/docs/reference/templates/protonpass-functions/protonPass.md
````markdown
# `protonPass` *uri*

`protonPass` returns the item associated with *uri* from [Proton
Pass][protonpass] using the [Proton Pass CLI][protonpass-cli].

!!! example

    ```
    {{ protonPass "pass://$SHARE_ID/$ITEM_ID/$FIELD" }}
    ```

[protonpass]: https://proton.me/pass
[protonpass-cli]: https://protonpass.github.io/pass-cli/
````

## File: assets/chezmoi.io/docs/reference/templates/protonpass-functions/protonPassJSON.md
````markdown
# `protonPassJSON` *uri*

`protonPassJSON` returns the structured data associated with *uri* from [Proton
Pass][protonpass] using the [Proton Pass CLI][protonpass-cli].

!!! example

    ```
    {{ (protonPassJSON "pass://$SHARE_ID/$ITEM_ID").item.content.content.key.password }}
    ```

[protonpass]: https://proton.me/pass
[protonpass-cli]: https://protonpass.github.io/pass-cli/
````

## File: assets/chezmoi.io/docs/reference/templates/secret-functions/index.md
````markdown
# Generic secret functions

The `secret*` template functions return the output of the generic secret command
defined by the `secret.command` configuration variable.
````

## File: assets/chezmoi.io/docs/reference/templates/secret-functions/secret.md
````markdown
# `secret` [*arg*...]

`secret` returns the output of the generic secret command defined by the
`secret.command` configuration variable with `secret.args` and *arg*s with
leading and trailing whitespace removed. The output is cached so multiple calls
to `secret` with the same *arg*s will only invoke the generic secret command
once.
````

## File: assets/chezmoi.io/docs/reference/templates/secret-functions/secretJSON.md
````markdown
# `secretJSON` [*arg*...]

`secretJSON` returns structured data from the generic secret command defined by
the `secret.command` configuration variable with `secret.args` and *arg*s. The
output is parsed as JSON. The output is cached so multiple calls to `secret`
with the same *args* will only invoke the generic secret command once.
````

## File: assets/chezmoi.io/docs/reference/templates/vault-functions/vault.md
````markdown
# `vault` *key*

`vault` returns structured data from [Vault][vault] using the [Vault CLI][cli]
(`vault`). *key* is passed to `vault kv get -format=json $KEY` and the output
from `vault` is parsed as JSON. The output from `vault` is cached so calling
`vault` multiple times with the same *key* will only invoke `vault` once.

!!! example

    ```
    {{ (vault "$KEY").data.data.password }}
    ```

[vault]: https://www.vaultproject.io/
[cli]: https://www.vaultproject.io/docs/commands/
````

## File: assets/chezmoi.io/docs/reference/templates/directives.md
````markdown
# Directives

File-specific template options can be set using template directives in the
template of the form:

    chezmoi:template:$KEY=$VALUE

which sets the template option `$KEY` to `$VALUE`. `$VALUE` must be quoted if it
contains spaces or double quotes. Multiple key/value pairs may be specified on a
single line.

Lines containing template directives are removed to avoid parse errors from any
delimiters. If multiple directives are present in a file, later directives
override earlier ones.

## Delimiters

By default, chezmoi uses the standard `text/template` delimiters `{{` and `}}`.
If a template contains the string:

    chezmoi:template:left-delimiter=$LEFT right-delimiter=$RIGHT

Then the delimiters `$LEFT` and `$RIGHT` are used instead. Either or both of
`left-delimiter=$LEFT` and `right-delimiter=$RIGHT` may be omitted. If either
`$LEFT` or `$RIGHT` is empty then the default delimiter (`{{` and `}}`
respectively) is set instead.

The delimiters are specific to the file in which they appear and are not
inherited by templates called from the file.

!!! example

    ```sh
    #!/bin/sh
    # chezmoi:template:left-delimiter="# [[" right-delimiter=]]

    # [[ "true" ]]
    ```

## Encoding

Templates are always written in UTF-8 with no byte order mark.

By default, the result of executing a template is also UTF-8 with no
byte order mark but this can be transformed into another encoding with the
template directive:

    chezmoi:template:encoding=$ENCODING

where `$ENCODING` is one of:

| Encoding        | Description                                  |
| --------------- | -------------------------------------------- |
| `utf-8`         | UTF-8 with no byte order mark                |
| `utf-8-bom`     | UTF-8 with a byte order mark                 |
| `utf-16-be`     | Big-endian UTF-16 with no byte order mark    |
| `utf-16-be-bom` | Big-endian UTF-16 with a byte order mark     |
| `utf-16-le`     | Little-endian UTF-16 with no byte order mark |
| `utf-16-le-bom` | Little-endian UTF-16 with a byte order mark  |

!!! example

    ```
    {{/* chezmoi:template:encoding=utf-16-le */}}
    ```

## Format indent

By default, chezmoi's `toJson`, `toToml`, and `toYaml` template functions use
the default indent of two spaces. The indent can be overridden with:

    chezmoi:template:format-indent=$STRING

to set the indent to be the literal `$STRING`, or

    chezmoi:template:format-indent-width=$WIDTH

to set the indent to be `$WIDTH` spaces.

!!! example

    ```
    {{/* chezmoi:template:format-indent="\t" */}}
    {{ dict "key" "value" | toJson }}
    ```

!!! example

    ```
    {{/* chezmoi:template:format-indent-width=4 */}}
    {{ dict "key" "value" | toYaml }}
    ```

## Line endings

Many of the template functions available in chezmoi primarily use UNIX-style
line endings (`lf`/`\n`), which may result in unexpected output when running
`chezmoi diff` on a `modify_` template. These line endings can be overridden
with a template directive:

    chezmoi:template:line-endings=$VALUE

`$VALUE` can be an arbitrary string or one of:

| Value    | Effect                                                               |
| -------- | -------------------------------------------------------------------- |
| `crlf`   | Use Windows line endings (`\r\n`)                                    |
| `lf`     | Use UNIX-style line endings (`\n`)                                   |
| `native` | Use platform-native line endings (`crlf` on Windows, `lf` elsewhere) |

## Missing keys

By default, chezmoi will return an error if a template indexes a map with a key
that is not present in the map. This behavior can be changed globally with the
`template.options` configuration variable or with a template directive:

    chezmoi:template:missing-key=$VALUE

`$VALUE` can be one of:

| Value     | Effect                                                                                        |
| --------- | --------------------------------------------------------------------------------------------- |
| `error`   | Return an error on any missing key (default)                                                  |
| `invalid` | Ignore missing keys. If printed, the result of the index operation is the string `<no value>` |
| `zero`    | Ignore missing keys. If printed, the result of the index operation is the zero value          |
````

## File: assets/chezmoi.io/docs/reference/templates/index.md
````markdown
# Templates

chezmoi executes templates using [`text/template`][go-template]. The result is
treated differently depending on whether the target is a file or a symlink.

If target is a file, then:

- If the result is an empty string, then the file is removed.

- Otherwise, the target file contents are result.

If the target is a symlink, then:

- Leading and trailing whitespace are stripped from the result.

- If the result is an empty string, then the symlink is removed.

- Otherwise, the target symlink target is the result.

chezmoi executes templates using `text/template`'s `missingkey=error` option,
which means that misspelled or missing keys will raise an error. This can be
overridden by setting a list of options in the configuration file.

!!! hint

    For a full list of template options, see [`Template.Option`][option].

!!! example

    ```toml title="~/.config/chezmoi/chezmoi.toml"
    [template]
        options = ["missingkey=zero"]
    ```

[go-template]: https://pkg.go.dev/text/template
[option]: https://pkg.go.dev/text/template?tab=doc#Template.Option
````

## File: assets/chezmoi.io/docs/reference/templates/variables.md
````markdown
# Variables

chezmoi provides the following automatically-populated variables:

| Variable                     | Type     | Value                                                                                                                                                    |
| ---------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.chezmoi.arch`              | string   | Architecture, e.g. `amd64`, `arm`, etc. as returned by [runtime.GOARCH][constants]                                                                       |
| `.chezmoi.args`              | []string | The arguments passed to the `chezmoi` command, starting with the program command                                                                         |
| `.chezmoi.cacheDir`          | string   | The cache directory                                                                                                                                      |
| `.chezmoi.config`            | object   | The configuration, as read from the config file                                                                                                          |
| `.chezmoi.configFile`        | string   | The path to the configuration file used by chezmoi                                                                                                       |
| `.chezmoi.destDir`           | string   | The destination directory                                                                                                                                |
| `.chezmoi.executable`        | string   | The path to the `chezmoi` executable, if available                                                                                                       |
| `.chezmoi.fqdnHostname`      | string   | The fully-qualified domain name hostname of the machine chezmoi is running on                                                                            |
| `.chezmoi.gid`               | string   | The primary group ID                                                                                                                                     |
| `.chezmoi.group`             | string   | The group of the user running chezmoi                                                                                                                    |
| `.chezmoi.homeDir`           | string   | The home directory of the user running chezmoi                                                                                                           |
| `.chezmoi.hostname`          | string   | The hostname of the machine chezmoi is running on, up to the first `.`                                                                                   |
| `.chezmoi.kernel`            | object   | Contains information from `/proc/sys/kernel`. Linux only, useful for detecting specific kernels (e.g. Microsoft's WSL kernel)                            |
| `.chezmoi.os`                | string   | Operating system, e.g. `darwin`, `linux`, etc. as returned by [runtime.GOOS][constants]                                                                  |
| `.chezmoi.osRelease`         | object   | The information from `/etc/os-release`, Linux only, run `chezmoi data` to see its output                                                                 |
| `.chezmoi.pathListSeparator` | string   | The path list separator, typically `;` on Windows and `:` on other systems. Used to separate paths in environment variables. i.e., `/bin:/sbin:/usr/bin` |
| `.chezmoi.pathSeparator`     | string   | The path separator, typically `\` on windows and `/` on unix. Used to separate files and directories in a path. i.e., `c:\see\dos\run`                   |
| `.chezmoi.sourceDir`         | string   | The source directory                                                                                                                                     |
| `.chezmoi.sourceFile`        | string   | The path of the template relative to the source directory                                                                                                |
| `.chezmoi.targetFile`        | string   | The absolute path of the target file for the template                                                                                                    |
| `.chezmoi.uid`               | string   | The user ID                                                                                                                                              |
| `.chezmoi.username`          | string   | The username of the user running chezmoi                                                                                                                 |
| `.chezmoi.version.builtBy`   | string   | The program that built the `chezmoi` executable, if set                                                                                                  |
| `.chezmoi.version.commit`    | string   | The git commit at which the `chezmoi` executable was built, if set                                                                                       |
| `.chezmoi.version.date`      | string   | The timestamp at which the `chezmoi` executable was built, if set                                                                                        |
| `.chezmoi.version.version`   | string   | The version of chezmoi                                                                                                                                   |
| `.chezmoi.windowsVersion`    | object   | Windows version information, if running on Windows                                                                                                       |
| `.chezmoi.workingTree`       | string   | The working tree of the source directory                                                                                                                 |

`.chezmoi.windowsVersion` contains the following keys populated from the
registry key
`Computer\HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows
NT\CurrentVersion`.

| Key                         | Type    |
| --------------------------- | ------- |
| `currentBuild`              | string  |
| `currentMajorVersionNumber` | integer |
| `currentMinorVersionNumber` | integer |
| `currentVersion`            | string  |
| `displayVersion`            | string  |
| `editionID`                 | string  |
| `productName`               | string  |

Additional variables can be defined in the config file in the `data` section.
Variable names must consist of a letter and be followed by zero or more letters
and/or digits.

[constants]: https://pkg.go.dev/runtime?tab=doc#pkg-constants
````

## File: assets/chezmoi.io/docs/reference/application-order.md
````markdown
# Application order

chezmoi is deterministic in its order of application. The order is:

1. Read the source state.
2. Read the destination state.
3. Compute the target state.
4. Run `run_before_` scripts in alphabetical order.
5. Update entries in the target state (files, directories, externals, scripts,
   symlinks, etc.) in alphabetical order of their target name. Directories
   (including those created by externals) are updated before the files they
   contain.
6. Run `run_after_` scripts in alphabetical order.

Target names are considered after all attributes are stripped.

!!! example

    Given `create_alpha` and `modify_dot_beta` in the source state, `.beta`
    will be updated before `alpha` because `.beta` sorts before `alpha`.

chezmoi assumes that the source or destination states are not modified while
chezmoi is being executed. This assumption permits significant performance
improvements, including allowing chezmoi to only read files from the source and
destination states if they are needed to compute the target state.

chezmoi's behavior when the above assumptions are violated is undefined. For
example, using a `run_before_` script to update files in the source or
destination states violates the assumption that the source and destination
states do not change while chezmoi is running.

!!! note

    External sources are updated during the update phase; it is inadvisable for
    a `run_before_` script to depend on an external applied *during* the update
    phase. `run_after_` scripts may freely depend on externals.
````

## File: assets/chezmoi.io/docs/reference/concepts.md
````markdown
# Concepts

chezmoi computes the target state for the current machine and then updates the
destination directory, where:

* The *destination directory* is the directory that chezmoi manages, usually
  your home directory, `~`.

* A *target* is a file, directory, or symlink in the destination directory.

* The *destination state* is the current state of all the targets in the
  destination directory.

* The *source state* declares the desired state of your home directory,
  including templates that use machine-specific data. It contains only regular
  files and directories.

* The *source directory* is where chezmoi stores the source state. By default
  it is `~/.local/share/chezmoi`.

* The *config file* contains machine-specific data. By default it is
  `~/.config/chezmoi/chezmoi.toml`.

* The *target state* is the desired state of the destination directory. It is
  computed from the source state, the config file, and the destination state.
  The target state includes regular files and directories, and may also include
  symbolic links, scripts to be run, and targets to be removed.

* The *working tree* is the git working tree. Normally it is the same as the
  source directory, but can be a parent of the source directory.
````

## File: assets/chezmoi.io/docs/reference/index.md
````markdown
# Reference

Welcome to the reference section of the chezmoi documentation.

This reference covers the following topics:

- [Key concepts](/reference/concepts.md)
- [Source state attributes](/reference/source-state-attributes.md)
- [Target types](/reference/target-types.md)
- [Application order of changes](/reference/application-order.md)
- [Configuration file](/reference/configuration-file/index.md)
- [Special files](/reference/special-files/index.md) and
  [special directories](/reference/special-directories/index.md)
- [Command line flags](/reference/command-line-flags/index.md)
- [Commands](/reference/commands/index.md)
- [Templates](/reference/templates/index.md)
  - [Variables](/reference/templates/variables.md)
  - [Directives](/reference/templates/directives.md)
  - [Functions](/reference/templates/functions/index.md)
- [Plugins](/reference/plugins.md)
- [Release history](/reference/release-history.md)
````

## File: assets/chezmoi.io/docs/reference/plugins.md
````markdown
# Plugins

chezmoi supports plugins, similar to git.

If you run `chezmoi command` where *command* is not a builtin chezmoi command
then chezmoi will look for a binary called `chezmoi-command` in your `$PATH`. If
such a binary is found then chezmoi will execute it. Otherwise, chezmoi will
report an unknown command error.
````

## File: assets/chezmoi.io/docs/reference/source-state-attributes.md
````markdown
# Source state attributes

chezmoi stores the source state of files, symbolic links, and directories in
regular files and directories in the source directory (`~/.local/share/chezmoi`
by default). This location can be overridden with the `-S` flag or by giving a
value for `sourceDir` in the configuration file. Directory targets are
represented as directories in the source state. All other target types are
represented as files in the source state. Some state is encoded in the source
file names.

Attributes can be changed by renaming the file in the source state or with the
[chattr][chattr] command.

The following prefixes and suffixes are special, and are collectively referred
to as "attributes":

| Prefix        | Effect                                                                                           |
| ------------- | ------------------------------------------------------------------------------------------------ |
| `after_`      | Run script after updating the destination                                                        |
| `before_`     | Run script before updating the destination                                                       |
| `create_`     | Ensure that the file exists, and create it with contents if it does not                          |
| `dot_`        | Rename to use a leading dot, e.g. `dot_foo` becomes `.foo`                                       |
| `empty_`      | Ensure the file exists, even if is empty. By default, empty files are removed                    |
| `encrypted_`  | Encrypt the file in the source state                                                             |
| `external_`   | Ignore attributes in child entries                                                               |
| `exact_`      | Remove anything not managed by chezmoi                                                           |
| `executable_` | Add executable permissions to the target file                                                    |
| `literal_`    | Stop parsing prefix attributes                                                                   |
| `modify_`     | Treat the contents as a script that modifies an existing file                                    |
| `once_`       | Only run the script if its contents have not been run successfully before                        |
| `onchange_`   | Only run the script if its contents have not been run successfully before with the same filename |
| `private_`    | Remove all group and world permissions from the target file or directory                         |
| `readonly_`   | Remove all write permissions from the target file or directory                                   |
| `remove_`     | Remove the file or symlink if it exists or the directory if it is empty                          |
| `run_`        | Treat the contents as a script to run                                                            |
| `symlink_`    | Create a symlink instead of a regular file                                                       |

| Suffix     | Effect                                              |
| ---------- | --------------------------------------------------- |
| `.literal` | Stop parsing suffix attributes                      |
| `.tmpl`    | Treat the contents of the source file as a template |

Different target types allow different prefixes and suffixes. The order of
prefixes is important.

| Target type      | Source type | Allowed prefixes in order                                                         | Allowed suffixes |
| ---------------- | ----------- | --------------------------------------------------------------------------------- | ---------------- |
| Directory        | Directory   | `remove_`, `external_`, `exact_`, `private_`, `readonly_`, `dot_`                 | *none*           |
| Regular file     | File        | `encrypted_`, `private_`, `readonly_`, `empty_`, `executable_`, `dot_`            | `.tmpl`          |
| Create file      | File        | `create_`, `encrypted_`, `private_`, `readonly_`, `empty_`, `executable_`, `dot_` | `.tmpl`          |
| Modify file      | File        | `modify_`, `encrypted_`, `private_`, `readonly_`, `executable_`, `dot_`           | `.tmpl`          |
| Remove file      | File        | `remove_`, `dot_`                                                                 | *none*           |
| Script           | File        | `run_`, `once_` or `onchange_`, `before_` or `after_`                             | `.tmpl`          |
| Symbolic link    | File        | `symlink_`, `dot_`                                                                | `.tmpl`          |

The `literal_` prefix and `.literal` suffix can appear anywhere and stop
attribute parsing. This permits filenames that would otherwise conflict with
chezmoi's attributes to be represented.

In addition, if the source file is encrypted, the suffix `.age` (when age
encryption is used) or `.asc` (when gpg encryption is used) is stripped. These
suffixes can be overridden with the `age.suffix` and `gpg.suffix` configuration
variables.

chezmoi ignores all files and directories in the source directory that begin
with a `.` with the exception of files and directories that begin with
`.chezmoi`.

[chattr]: /reference/commands/chattr.md
````

## File: assets/chezmoi.io/docs/reference/target-types.md
````markdown
# Target types

chezmoi will create, update, and delete files, directories, and symbolic links
in the destination directory, and run scripts. chezmoi deterministically
performs actions in ASCII order of their target name.

!!! example

    Given a file `dot_a`, a script `run_z`, and a directory `exact_dot_c`, chezmoi
    will first create `.a`, create `.c`, and then execute `run_z`.

## Files

Files are represented by regular files in the source state. The `encrypted_`
attribute determines whether the file in the source state is encrypted. The
`executable_` attribute will set the executable bits in the target state,
and the `private_` attribute will clear all group and world permissions. The
`readonly_` attribute will clear all write permission bits in the target state.
Files with the `.tmpl` suffix will be interpreted as templates. If the target
contents are empty then the file will be removed, unless it has an `empty_`
prefix.

### Create file

Files with the `create_` prefix will be created in the target state with the
contents of the file in the source state if they do not already exist. If the
file in the destination state already exists then its contents will be left
unchanged.

### Modify file

Files with the `modify_` prefix are treated as scripts that modify an existing
file.

If the file contains the string `chezmoi:modify-template`, then all lines
containing that string will be removed, and the rest of the file will be
interpreted as a template. The template is executed with the existing file's
contents passed as a string in `.chezmoi.stdin`. The result of the template
execution becomes the new contents of the file.

Otherwise, the script receives the current contents of the target file on
standard input and must write the new contents to standard output.
If the target file does not exist, the script's standard input will be empty,
and the script is responsible for generating the complete file contents.

### Remove entry

Files with the `remove_` prefix will cause the corresponding entry (file,
directory, or symlink) to be removed in the target state.

## Directories

Directories are represented by regular directories in the source state. The
`exact_` attribute causes chezmoi to remove any entries in the target state that
are not explicitly specified in the source state, and the `private_` attribute
causes chezmoi to clear all group and world permissions. The `readonly_`
attribute will clear all write permission bits.

## Symbolic links

Symbolic links are represented by regular files in the source state with the
prefix `symlink_`. The contents of the file will have a trailing newline
stripped, and the result be interpreted as the target of the symbolic link.
Symbolic links with the `.tmpl` suffix in the source state are interpreted as
templates. If the target of the symbolic link is empty or consists only of
whitespace, then the target is removed.

## Scripts

Scripts are represented as regular files in the source state with prefix `run_`.
The file's contents (after being interpreted as a template if it has a `.tmpl`
suffix) are executed.

Scripts are executed on every `chezmoi apply`, unless they have the `once_` or
`onchange_` attribute. `run_once_` scripts are only executed if a script with
the same contents has not been run successfully before, i.e. if the script is
new or if its contents have changed, or if it previously failed. `run_onchange_`
scripts are executed whenever their contents change, even if a script with the
same contents has run successfully before.

Scripts with the `before_` attribute are executed before any files, directories,
or symlinks are updated. Scripts with the `after_` attribute are executed after
all files, directories, and symlinks have been updated. Scripts without an
`before_` or `after_` attribute are executed in ASCII order of their target
names with respect to files, directories, and symlinks.

Scripts will normally run with their working directory set to their equivalent
location in the destination directory. If the equivalent location in the
destination directory either does not exist or is not a directory, then chezmoi
will walk up the script's directory hierarchy and run the script in the first
directory that exists and is a directory.

!!! example

    A script in `~/.local/share/chezmoi/dir/run_script` will be run with a working
    directory of `~/dir`.

chezmoi sets a number of `CHEZMOI*` environment variables when running scripts,
corresponding to commonly-used template data variables. Extra environment
variables can be set in the `env` or `scriptEnv` configuration variables.

Scripts are executed using an interpreter, if configured. See the [section on
interpreters][interpreters].

## `symlink` mode

By default, chezmoi will create regular files and directories. Setting `mode =
"symlink"` will make chezmoi behave more like a dotfile manager that uses
symlinks by default, i.e. `chezmoi apply` will make dotfiles symlinks to files
in the source directory if the target is a regular file and is not
encrypted, executable, private, or a template.

[interpreters]: /reference/configuration-file/interpreters.md
````

## File: README.md
````markdown
# ![chezmoi logo](assets/images/logo-144px.svg) chezmoi

[![GitHub Release](https://img.shields.io/github/release/twpayne/chezmoi.svg)](https://github.com/twpayne/chezmoi/releases)

Manage your dotfiles across multiple diverse machines, securely.

chezmoi's documentation is at [chezmoi.io](https://chezmoi.io/).

If you're contributing to chezmoi, then please read the [developer guide](https://www.chezmoi.io/developer-guide/).

## Contributors

![Contributor avatars](https://contrib.rocks/image?repo=twpayne/chezmoi&max=1024)

## License

MIT
````
