.. meta::
   :description: How to build, package and publish plugins for Wunjo Make.

#############
Wunjo Plugins
#############

A Wunjo Make plugin is a small Python program plus a manifest. The editor runs
it on a clip, a detected face or a text prompt, and places the result back on
the timeline or in the Project Bin. Plugins are how Wunjo Make gets its AI tools:
face swap, lip sync, voice cloning and the rest all ship this way.

This section is for people who **write** plugins. To install and use them in
the editor, see :doc:`/make/ai_features/index`.

.. container:: toctile

    .. container:: tile

       :doc:`format`
          Folder layout, every ``plugin.json`` field, targets and results.

    .. container:: tile

       :doc:`authoring-guide`
          The entry-point protocol, environments, models, API keys and parameters.

    .. container:: tile

       :doc:`examples`
          Four copy-paste skeletons: local video, local audio, API generator, face.

    .. container:: tile

       :doc:`limitations`
          What a plugin may not do, sandbox paths, secrets and sizing rules.

The reference plugins live in the
`plugins folder <https://github.com/wladradchenko/wunjo.wladradchenko.ru/tree/main/plugins>`__
of the Wunjo repository, together with ``pack.py``, which turns a plugin folder
into a ``.wmplugin`` archive.

.. toctree::
   :hidden:

   format
   authoring-guide
   examples
   limitations
   legacy-modules-compatibility
