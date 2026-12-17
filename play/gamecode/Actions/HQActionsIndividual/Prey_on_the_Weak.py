async def prey_on_the_weak(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Synapse":
            name_synapse = primary_player.get_name_given_pos(planet_pos, unit_pos)
            primary_player.sacrifice_card_in_play(planet_pos, unit_pos)
            og_pla, og_pos = self.action_object.position_of_actioned_card
            if unit_pos < og_pos:
                self.action_object.position_of_actioned_card = (og_pla, og_pos - 1)
            self.choice_context = "Choose a new Synapse: (PotW)"
            self.choices_available = primary_player.synapse_list
            try:
                self.choices_available.remove(name_synapse)
            except ValueError:
                pass
            self.name_player_making_choices = primary_player.name_player
            self.resolving_search_box = True
