import copy

async def novokh_dynasty_burying(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if self.misc_target_choice:
        if not primary_player.cards_in_reserve[chosen_planet]:
            card = copy.deepcopy(self.preloaded_find_card(self.misc_target_choice))
            card.deepstrike = 99
            primary_player.cards_in_reserve[chosen_planet].append(card)
            reaction.misc_counter = reaction.misc_counter - 1
            if reaction.misc_counter > 0:
                self.choices_available = copy.deepcopy(reaction.misc_misc)
                self.choice_context = "ND: Faction"
                self.name_player_making_choices = primary_player.name_player
                self.resolving_search_box = True
            else:
                self.delete_reaction()
