async def sanguinary_guard(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == self.last_planet_checked_for_battle:
            if game_update_string[1] == primary_player.get_number():
                if primary_player.get_ability_given_pos(planet_pos, unit_pos) == "Sanguinary Guard":
                    primary_player.return_card_to_hand(planet_pos, unit_pos)
                    self.delete_reaction()
