.. meta::
   :description: The Wunjo Make manual: the open source video editor with AI tools
   :keywords: Wunjo, Wunjo Make, documentation, user manual, video editor, open source, free, AI, help, learn

.. metadata-placeholder

   :authors: - Eugen Mohr
             - Julius Künzel <jk.kdedev@smartlab.uber.space

   :license: Creative Commons License SA 4.0


##########
Wunjo Make
##########

Wunjo Make is a free and open source video editor for Linux, Windows and macOS,
with AI tools added through plugins and an assistant that edits alongside you.
This manual covers version |version|. Check out :doc:`what's new </make/more_information/whats_new>`.

Wunjo Make is built on `Kdenlive <https://kdenlive.org>`__, and so is this manual.
If you know Kdenlive, start with :doc:`/make/more_information/differences_from_kdenlive`.

###############
Getting started
###############

.. container:: toctile

    .. container:: tile no-descr

        :ref:`Introduction`
            
          

    .. container:: tile no-descr

        :ref:`Installation`


    .. container:: tile

        :ref:`quickstart`
           Basic workflow with a video example.

    .. container:: tile no-descr

         :doc:`/make/getting_started/tutorials`


###########
AI features
###########

.. container:: toctile

    .. container:: tile

       :doc:`/make/ai_features/installing_plugins`
          Add plugins for faces, voices and lip sync

    .. container:: tile

       :doc:`/make/ai_features/face_and_voice`
          Face Swap, Live Portrait, Lip Sync, Clone Voice, Separator

    .. container:: tile

       :doc:`/make/ai_features/assistant`
          Edit by chatting, with a local model or your own agent

    .. container:: tile

       :doc:`Build a plugin </plugins/index>`
          Documented in Wunjo Plugins


##############
User Interface
##############

.. container:: toctile

    .. container:: tile

       :ref:`user_interface`
          Introduction to Wunjo's window system and widgets

    .. container:: tile

       :doc:`Project Settings </make/project_and_asset_management/project_settings>`
          Setting the correct project values

    .. container:: tile

       Key components
          :doc:`Project Bin </make/project_and_asset_management/project_bin>`

          :ref:`Timeline`

          :ref:`Monitors <ui-monitors>`

          :ref:`toolbars`

    .. container:: tile

       :ref:`ui-keyboard_shortcuts`
          Improve your workflow by using the keyboard


########
Workflow
########
  
.. container:: toctile

    .. container:: tile

        .. figure:: /make/images/intro_page/Index_Logging.png
           :target: project_and_asset_management.html

        :doc:`project_and_asset_management`
           Load files into Wunjo and be prepared

           Starting video editing

    .. container:: tile

        .. figure:: /make/images/intro_page/Index_Editing.png
           :target: cutting_and_assembling.html

        :ref:`cutting_and_assembling`
           Start editing in the Timeline

           See how the time line and the monitors are working

    .. container:: tile

       .. figure:: /make/images/intro_page/Index_Effects.png
          :target: effects_and_filters.html

       :doc:`Effects and Filters <effects_and_filters>`
          Add video and audio effects and filters

          Create Titles and Subtitles and use Speech to Text

          Make color correction

    .. container:: tile

       .. figure:: /make/images/intro_page/index_transitions.webp
          :target: compositing.html

       :doc:`Transitions and Compositions </make/compositing>`
          Add transitions between clips to advance your story

          Add artistic and aesthetic compositions
          

    .. container:: tile

       .. figure:: /make/images/intro_page/index_titles.gif
          :target: titles_and_graphics.html

       :doc:`Titles and Graphics </make/titles_and_graphics/titles_and_graphics>`
          Add titles and graphics to your video

          Integration with Glaxnimate for vector animations
          

    .. container:: tile

       .. figure:: /make/images/intro_page/Index_Rendering.png
          :target: exporting.html

       :ref:`exporting`
          Render out your final video for distributing


#######################################
Troubleshooting, Glossary, Get Involved
#######################################

.. container:: toctile

   .. container:: tile

      :doc:`Troubleshooting </make/troubleshooting>`
         Solving specific :ref:`troubleshooting-windows_issues`

         General problem solving

   .. container:: tile

      `Bug Reports <https://kdenlive.org/bug-reports/>`__
         How to file a bug.

   .. container:: tile

      :doc:`/make/glossary`
         References and further information


   .. container:: tile

      `Get Involved <https://community.kde.org/Kdenlive/Workgroup/Documentation/>`__
         Contribute to this Manual


.. toctree::
   :hidden:
     
   getting_started
   ai_features/index
   user_interface
   project_and_asset_management
   cutting_and_assembling
   effects_and_filters
   compositing
   titles_and_graphics/titles_and_graphics
   exporting
   troubleshooting
   tips_and_tricks/index
   glossary
   more_information/index
