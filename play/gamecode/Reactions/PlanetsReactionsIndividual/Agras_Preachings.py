async def agras_preachings(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if secondary_player.count_units_at_planet(chosen_planet) > 0:
        if len(primary_player.deck) > 5:
            primary_player.number_cards_to_search = 6
            for i in range(len(primary_player.headquarters)):
                if primary_player.get_ability_given_pos(-2, i) == "Gladius Strike Force":
                    if primary_player.headquarters[i].counter > 0:
                        primary_player.number_cards_to_search += 2
            if primary_player.number_cards_to_search > len(primary_player.deck):
                primary_player.number_cards_to_search = len(primary_player.deck)
            self.choices_available = primary_player.deck[:primary_player.number_cards_to_search]
            self.create_choices(
                self.choices_available,
                general_imaging_format="All"
            )
            self.choice_context = "Agra's Preachings choices"
            self.name_player_making_choices = primary_player.name_player
            self.resolving_search_box = True
            reaction.misc_counter = 0
            reaction.misc_target_planet = chosen_planet
        else:
            self.delete_reaction()
