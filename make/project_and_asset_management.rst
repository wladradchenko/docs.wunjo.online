.. meta::
   :description: Wunjo Documentation - Project and Asset Management
   :keywords: KDE, Wunjo, file loading, start video editing, first steps, documentation, user manual, video editor, open source, free, learn, easy, project, asset, management, assets

.. metadata-placeholder

   :authors: - Eugen Mohr
             - Bernd Jordan (https://discuss.kde.org/u/berndmj)
             
   :license: Creative Commons License SA 4.0



############################
Project and Asset Management
############################


.. toctree::
   :hidden:

   /make/project_and_asset_management/project_settings
   /make/project_and_asset_management/project_bin
   /make/project_and_asset_management/media_browser
   /make/project_and_asset_management/library
   /make/project_and_asset_management/capturing_video
   /make/project_and_asset_management/capturing_audio
   /make/project_and_asset_management/project_notes
   /make/project_and_asset_management/file_management


Wunjo works with projects. A project contains all the :term:`assets <Asset>` (sources), the :term:`timeline` with your :term:`clips <Clip>` in different :term:`tracks <Track>`, the cuts and trims, :term:`compositions<Composition>` and :term:`transitions <Transition>`, :doc:`annotations </make/project_and_asset_management/project_notes>`, :term:`markers`, :term:`timeline marker <Timeline Marker (former Guide)>` - in short, everything you and Wunjo need to produce a video file as the result of your work.

.. hint:: 
   When creating a project, select a project profile with the final video in mind. The :doc:`project settings </make/project_and_asset_management/project_settings>` determine the resolution (e.g. 1920x1080), the frame rate (e.g. 25 fps), other :doc:`metadata </make/project_and_asset_management/project_settings/tab_meta_data>`, and how to deal with the project's assets.

.. note::
   You can change the project profile later but it is not recommended as it may lead to undesirable results, in particular when you use keyframes.

The :doc:`Project Bin </make/project_and_asset_management/project_bin>` holds all your assets. You can load (or import) video and audio files, single images or entire :doc:`image sequences </make/project_and_asset_management/project_bin/image_sequence>`, create :doc:`color </make/project_and_asset_management/project_bin/color_clip>` and :doc:`title clips </make/titles_and_graphics/titles/titles>`, :doc:`animations </make/titles_and_graphics/graphics_and_animations/glaxnimate>`, and download assets from various :doc:`online sources </make/project_and_asset_management/project_bin/online_resources>` directly into your project.

While the project bin is for a specific project, you can use the :doc:`library </make/project_and_asset_management/library>` feature to store assets for use in other projects. That is also the only way to share or copy assets between projects.

Wunjo offers limited :doc:`video </make/project_and_asset_management/capturing_video>` and :doc:`audio </make/project_and_asset_management/capturing_audio>` capturing functionality, for example to create voice overs, or use screenshots.

You can :doc:`take notes </make/project_and_asset_management/project_notes>` for your project that capture timestamps for easy reference during the editing process. This is very useful for big and complex projects or productions.

Wunjo has an :doc:`auto-save feature </make/project_and_asset_management/file_management/auto_save>`, creates :doc:`backups </make/project_and_asset_management/file_management/backup>` in the background, and allows to :doc:`archive a project </make/project_and_asset_management/file_management/archiving>` with all the assets included.