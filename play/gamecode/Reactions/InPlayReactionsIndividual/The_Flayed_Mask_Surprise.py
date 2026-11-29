async def the_flayed_mask_surprise(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
                if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                    self.delete_reaction()
