async def nurgling_bomb(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    self.queue_special_damage_begins_sound()
    self.action_object.chosen_first_card = True
    found_nurgling_bomb_target_p1 = False
    for i in range(primary_player.count_units_at_planet(chosen_planet)):
        primary_player.get_card_given_pos(chosen_planet, i).choice_nurgling_bomb = ""
        if not primary_player.check_for_trait_given_pos(chosen_planet, i, "Nurgle"):
            primary_player.get_card_given_pos(chosen_planet, i).need_to_resolve_nurgling_bomb = True
            primary_player.set_aiming_reticle_in_play(chosen_planet, i, "blue")
            found_nurgling_bomb_target_p1 = True
    found_nurgling_bomb_target_p2 = False
    for i in range(secondary_player.count_units_at_planet(chosen_planet)):
        secondary_player.get_card_given_pos(chosen_planet, i).choice_nurgling_bomb = ""
        if not secondary_player.check_for_trait_given_pos(chosen_planet, i, "Nurgle"):
            if not secondary_player.get_immune_to_enemy_events(chosen_planet, i):
                secondary_player.get_card_given_pos(chosen_planet, i).need_to_resolve_nurgling_bomb = True
                secondary_player.set_aiming_reticle_in_play(chosen_planet, i, "blue")
                found_nurgling_bomb_target_p2 = True
    if found_nurgling_bomb_target_p1:
        self.action_object.player_with_action = primary_player.name_player
    elif found_nurgling_bomb_target_p2:
        self.action_object.player_with_action = secondary_player.name_player
    else:
        self.complete_nurgling_bomb(chosen_planet, primary_player)
