import os

def check_if_function_already_exists(existing_function_text):
    if existing_function_text == "    pass\n":
        return False
    if not existing_function_text:
        return False
    return True

def count_spaces_at_start_of_string(text: str):
    i = 0
    while (i < len(text)):
        if text[i] != ' ':
            return (i)
        i = i + 1
    return (i)

const_folder_loc = "/play/gamecode"

data_shmovement = [
    {
        "Folder": "Actions",
        "Src": "HQActions.py",
        "Dest": "HQActionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card",
        "required_text": "if self.action_object.action_chosen =="
    },
    {
        "Folder": "Actions",
        "Src": "InPlayActions.py",
        "Dest": "InPlayActionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card",
        "required_text": "if self.action_object.action_chosen =="
    },
    {
        "Folder": "Actions",
        "Src": "HandActions.py",
        "Dest": "HandActionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost",
        "required_text": "if self.action_object.action_chosen =="
    },
    {
        "Folder": "Actions",
        "Src": "DiscardActions.py",
        "Dest": "DiscardActionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard",
        "required_text": "if self.action_object.action_chosen =="
    },
    {
        "Folder": "Actions",
        "Src": "AttachmentHQActions.py",
        "Dest": "AttachmentHQActionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, player_owning_card, card_chosen, planet_pos, unit_pos, attachment_pos",
        "required_text": "if self.action_object.action_chosen =="
    },
    {
        "Folder": "Actions",
        "Src": "AttachmentInPlayActions.py",
        "Dest": "AttachmentInPlayActionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, player_owning_card, other_player, card_chosen, planet_pos, unit_pos, attachment_pos",
        "required_text": "if self.action_object.action_chosen =="
    },
    {
        "Folder": "Actions",
        "Src": "PlanetActions.py",
        "Dest": "PlanetActionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, chosen_planet",
        "required_text": "if self.action_object.action_chosen =="
    },
    {
        "Folder": "Reactions",
        "Src": "HQReaction.py",
        "Dest": "HQReactionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction",
        "required_text": "if current_reaction =="
    },
    {
        "Folder": "Reactions",
        "Src": "InPlayReaction.py",
        "Dest": "InPlayReactionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos",
        "required_text": "if current_reaction =="
    },
    {
        "Folder": "Reactions",
        "Src": "PlanetsReaction.py",
        "Dest": "PlanetsReactionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos",
        "required_text": "if current_reaction =="
    },
    {
        "Folder": "Reactions",
        "Src": "HandReaction.py",
        "Dest": "HandReactionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction",
        "required_text": "if current_reaction =="
    },
    {
        "Folder": "Reactions",
        "Src": "DiscardReaction.py",
        "Dest": "DiscardReactionsIndividual",
        "Paras": "self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction",
        "required_text": "if current_reaction =="
    }
]

for el in data_shmovement:
    folder = el["Folder"]
    src = el["Src"]
    dest = el["Dest"]
    paras = el["Paras"]
    required_text = el["required_text"]
    init_file_text = ""
    src_file_name = os.path.dirname(__file__) + const_folder_loc + "/" + folder + "/" + src
    dest_folder = os.path.dirname(__file__) + const_folder_loc + "/" + folder + "/" + dest
    init_file_name = dest_folder + "/__init__.py"
    if not os.path.exists(dest_folder):
        os.mkdir(dest_folder)
    print(src_file_name)
    with open(src_file_name, "r") as file:
        content = file.read()
        file.close()
    content_split = content.split("\n")
    for text in content_split:
        if required_text in text and count_spaces_at_start_of_string(text):
            pos_start = text.find("\"") + 1
            pos_end = text.find("\"", pos_start)
            action_name = text[pos_start:pos_end]
            function_name = action_name.replace("-", "_")
            function_name = function_name.replace("'", "")
            function_name = function_name.replace("!", "")
            function_name = function_name.replace(" ", "_")
            function_name = function_name.replace("+", "plus_")
            function_name = function_name.replace(",", "_")
            if function_name[0] == "_":
                function_name.replace("_", "minus_", count=1)
            if function_name[0].isnumeric():
                function_name = "Num_" + function_name
            file_name = function_name
            function_name = function_name.lower()
            init_file_text = init_file_text + "from ." + file_name + " import " + function_name + "\n"
            additional_file_content = ""
            import_text = ""
            file_name = os.path.dirname(__file__) + const_folder_loc + "/" + folder + "/" + dest + "/" + file_name + ".py"
            if os.path.exists(file_name):
                with open(file_name, "r") as temp_file:
                    temp_content = temp_file.read()
                    temp_content_split = temp_content.split(sep="\n")
                    i = 0
                    while "import" in temp_content_split[i]:
                        import_text = import_text + temp_content_split[i] + "\n"
                        i = i + 1
                    if temp_content_split[i] == "":
                        i = i + 1
                        import_text = import_text + "\n"
                    if len(temp_content_split) > i:
                        additional_file_content = "\n".join(temp_content_split[i + 1:])
                        if additional_file_content[-1] != "\n":
                            additional_file_content = additional_file_content + "\n"
                temp_file.close()
            function_declaration_text = "async def " + function_name + "(" + paras + "):\n"
            additional_file_content = additional_file_content.replace(function_declaration_text, "")
            import_text = import_text.replace(function_declaration_text, "")
            original_function_text = function_declaration_text
            function_declaration_text = import_text + function_declaration_text + additional_file_content
            with open(file_name, "w") as temp_file:
                temp_file.write(function_declaration_text)
                temp_file.close()
            temp_string = required_text + " \"" + action_name + "\""
            temp_content_split = content.split(sep="\n")
            for i in range(len(temp_content_split)):
                if temp_string in temp_content_split[i]:
                    j = i + 1
                    while j < len(temp_content_split):
                        if required_text in temp_content_split[j]:
                            break
                        j = j + 1
                    i = i + 1
                    function_text = ""
                    for text_block in temp_content_split[i:j]:
                        function_text = function_text + text_block.replace("    ", "", 1) + "\n"
                    replacement_text = "        await " + function_name + "(" + paras + ")"
                    loops = j - i
                    for _ in range(loops):
                        del temp_content_split[i]
                    temp_content_split.insert(i, replacement_text)
                    if not check_if_function_already_exists(additional_file_content):
                        function_declaration_text = original_function_text + function_text
                    with open(file_name, "w") as temp_file:
                        temp_file.write(function_declaration_text)
                        temp_file.close()
                    break
            content = "\n".join(temp_content_split)
    with open(init_file_name, "w") as file:
        file.write(init_file_text)
    print(content)
    with open(src_file_name, "w") as file:
        file.write(content)