async def the_plaguefathers_banner(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if primary_player.number == game_update_string[1]:
                if unit_pos != og_pos:
                    primary_player.remove_damage_from_pos(og_pla, og_pos, 1)
                    primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, can_shield=False, is_reassign=True)
                    self.delete_reaction()
            else:
                primary_player.remove_damage_from_pos(og_pla, og_pos, 1)
                secondary_player.resolve_moved_damage_to_pos(planet_pos, unit_pos, 1)
                self.delete_reaction()
