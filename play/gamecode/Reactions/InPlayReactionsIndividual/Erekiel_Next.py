async def erekiel_next(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
                primary_player.increase_faith_given_pos(planet_pos, unit_pos, 1)
                reaction.misc_counter = reaction.misc_counter - 1
                if reaction.misc_counter < 1:
                    self.delete_reaction()
