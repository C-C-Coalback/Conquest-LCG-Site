async def endless_legions(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    if reaction.chosen_first_card:
        if self.apoka or self.blackstone:
            if chosen_planet != self.last_planet_checked_for_battle:
                card_name = self.misc_target_choice
                card = self.preloaded_find_card(card_name)
                primary_player.add_card_to_planet(card, chosen_planet, already_exhausted=True)
                self.delete_reaction()
        else:
            card_name = self.misc_target_choice
            card = self.preloaded_find_card(card_name)
            primary_player.add_card_to_planet(card, chosen_planet)
            if primary_player.search_card_in_hq("Endless Legions", ready_relevant=True):
                self.create_reaction("Endless Legions", primary_player.name_player, (1, -1, -1))
            self.delete_reaction()
